# prithd/hyb-attn3-signed

## Resumen

`hyb_attn3-signed` es un modelo de lenguaje de investigacion de 21,5 millones de parametros (5,16 millones fuera de los embeddings) desarrollado por el usuario `prithd`. Se trata de un modelo base entrenado sobre 131 millones de tokens de FineWeb-Edu, disenado especificamente para estudiar arquitecturas hibridas de atencion lineal y atencion softmax, no para uso en produccion.

Su aportacion tecnica concreta es el uso de transiciones de estado con signo en las capas recurrentes Gated DeltaNet: la fuerza de escritura beta pasa de estar en (0, 1) a estar en (0, 2), lo que permite que la transicion a lo largo de la clave actual sea negativa. Esto habilita el seguimiento de estado de tipo paridad a longitudes arbitrarias, algo que las transiciones estrictamente positivas no pueden computar. El modelo combina 6 capas (5 de Gated DeltaNet con ShortConv causal y 1 de atencion softmax causal con RoPE) y emplea el tokenizador de Mistral-7B-v0.1 con vocabulario de 32k.

La relevancia del lanzamiento es metodologica: ofrece una medicion controlada y pre-registrada de que el cambio de signo compone con una arquitectura hibrida de una sola capa de atencion sin coste medible en modelado del lenguaje, con mejoras sustanciales en tareas sinteticas de seguimiento de estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 5 capas Gated DeltaNet con ShortConv causal + 1 capa de atencion softmax causal con RoPE y NTK scaling en test-time |
| Parametros totales | 21.539.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; extension a 1024-2048 y 4096-8192 mediante NTK scaling en test-time |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo tiene 6 capas, anchura 256, 8 cabezas y MLP SwiGLU con factor de expansion x3. Las capas 0-2 y 4-5 son Gated DeltaNet con ShortConv causal (Yang et al., 2412.06464); la capa 3 es atencion softmax causal con RoPE y NTK scaling en tiempo de inferencia para secuencias mas alla de 512 tokens. La innovacion clave reside en que la fuerza de escritura beta de la regla delta se situa en (0, 2) en lugar de (0, 1), permitiendo transiciones de estado negativas a lo largo de la clave actual; esto se apoya en Grazzi et al., 2411.12537, que demuestra que las transiciones solo positivas no pueden computar paridad a longitud arbitraria.

El entrenamiento se realizo sobre FineWeb-Edu (`sample-10BT`) con el tokenizador de Mistral-7B-v0.1 (vocabulario de 32k), contexto de 512 tokens, 8000 pasos con batch 32 (131 millones de tokens). Optimizador AdamW con learning rate 0.0015, betas (0.9, 0.95), weight decay 0.1, 2% de warm-up, cosine decay al 10% y gradient clipping 1.0. Se entrenaron tres semillas (seed 0 en la raiz, mas `seed1/` y `seed2/`) en una unica Kaggle T4 con autocast fp16, aproximadamente 63 minutos por semilla. El autor no reclama novedad: tanto las transiciones con signo como los hibridos recurrente/atencion estan publicados; lo que anade es una medicion controlada pre-registrada.

## Capacidades

- Generacion de texto en ingles como modelo base (no instruido ni ajustado con RLHF/DPO).
- Modelado de lenguaje autorregresivo con ventana de contexto nativa de 512 tokens, extensible a 8192 mediante NTK scaling en test-time.
- Seguimiento de estado en tareas sinteticas de grupos simetricos (paridad S2, S3, S5), con generalizacion a longitudes muy superiores a las de entrenamiento en paridad.
- Capacidad de copia de n-gramas y deteccion de tokens novedosos en contexto.
- No dispone de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles; el tokenizador subyacente cubre mas idiomas, pero el modelo solo se entreno con datos en ingles.

## Casos de uso

- Investigacion en arquitecturas de atencion lineal: el modelo permite reproducir y extender los experimentos de seguimiento de estado (paridad, S3, S5) comparando transiciones positivas frente a transiciones con signo en un entorno controlado con tres semillas.
- Estudio de hibridos recurrente/atencion: sirve como referencia para medir el coste de reducir la atencion softmax a una unica capa intercalada entre capas recurrentes, con perplejidad comparable a la variante sin signo.
- Validacion de tecnicas de extension de contexto: los datos de NTK scaling en test-time (perplejidad a 1024-2048 y 4096-8192) permiten evaluar estrategias de extrapolacion de longitud en modelos recurrentes.
- Analisis de robustez y domain shift: los resultados de repeticiones greedy, diversidad de 4-gramas, calibracion de predicciones y ruido de caracteres sirven como banco de pruebas para metricas de fiabilidad en modelos pequenos.
- Docencia y formacion: con 21,5 millones de parametros y entrenamiento en una T4 en aproximadamente una hora, es adecuado para cursos sobre arquitecturas modernas de atencion lineal y su implementacion en PyTorch puro.
- Reproduccion de experimentos pre-registrados: el repositorio incluye tres semillas y scripts de carga (`modeling_hyb_attn3.load_model`), lo que facilita replicar las tablas de resultados del autor.

## Benchmarks y rendimiento

Resultados de modelado del lenguaje sobre el split de test retenido (10 millones de tokens de FineWeb-Edu con decontaminacion por hash de documento, URL, texto exacto y 13-gramas; 1900 ventanas de 512 tokens; media de 3 semillas):

| Modelo (3 semillas, media ± SD) | ppl @512 | NLL tokens copiados | NLL tokens novedosos | ppl 1024-2048 (T=2048) | ppl 4096-8192 (T=8192) |
|---|---|---|---|---|---|
| Gated DeltaNet + ShortConv | 55,69 ± 0,11 | 2,095 ± 0,048 | 4,068 ± 0,002 | 60,36 ± 0,34 | 59,28 ± 0,23 |
| Softmax attention + NTK | 57,37 ± 0,07 | 1,557 ± 0,047 | 4,115 ± 0,002 | 143,70 ± 10,63 | 286,03 ± 19,10 |
| hyb_attn3-ntk (release anterior) | 52,93 ± 0,10 | 1,410 ± 0,027 | 4,038 ± 0,001 | 56,55 ± 0,34 | 60,07 ± 1,99 |
| hyb_attn3-signed (este modelo) | 52,92 ± 0,13 | 1,386 ± 0,013 | 4,038 ± 0,003 | 55,97 ± 0,37 | 58,52 ± 0,42 |

Seguimiento de estado sintetico (problemas de palabras de grupos simetricos, entrenados a longitud 64 y evaluados por posicion en secuencias de 1024):

| Forma del modelo (3 semillas) | paridad 33-64 (entrenado) | paridad 65-256 (extrapolacion) | S3 33-64 | S3 65-256 | S5 33-64 (azar 0,008) |
|---|---|---|---|---|---|
| Gated DeltaNet + ShortConv | 0,995 ± 0,006 | 0,576 ± 0,024 | 0,332 ± 0,007 | 0,182 ± 0,011 | 0,009 ± 0,001 |
| Softmax attention | 0,950 ± 0,068 | 0,522 ± 0,019 | 0,253 ± 0,065 | 0,169 ± 0,004 | 0,008 ± 0,001 |
| hyb_attn3 (release anterior) | 1,000 ± 0,000 | 0,586 ± 0,018 | 0,342 ± 0,037 | 0,189 ± 0,018 | 0,008 ± 0,000 |
| hyb_attn3-signed (este modelo) | 1,000 ± 0,000 | 0,996 ± 0,003 | 1,000 ± 0,000 | 0,816 ± 0,074 | 0,008 ± 0,001 |

Robustez y domain shift (validacion y sondas OOD, 3 semillas):

| Metrica | Este modelo | Release anterior | Unidades SD |
|---|---|---|---|
| Bucles de repeticion greedy (96 prompts/semilla) | 14,2% ± 3,0% | 11,8% ± 4,2% | +0,7 |
| Diversidad de 4-gramas (96 prompts/semilla) | 0,302 ± 0,015 | 0,291 ± 0,009 | +0,9 |
| Confianza menos exactitud en predicciones de copia (C-S) | -0,126 ± 0,016 | -0,113 ± 0,014 | -0,8 |
| Otras predicciones en contextos repetidos (C-S) | +0,067 ± 0,010 | +0,063 ± 0,001 | +0,6 |
| Ruido de caracteres, ΔNLL a p=0,05 | +2,349 ± 0,012 | +2,349 ± 0,043 | -0,0 |
| ppl in-domain (C-02, 200 ventanas) | 47,28 ± 0,18 | 47,37 ± 0,10 | -0,7 |
| HellaSwag ppl | 110,72 ± 2,25 | 112,73 ± 0,68 | -1,2 |
| LAMBADA-en ppl | 120,16 ± 1,08 | 120,34 ± 0,59 | -0,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (21,5 millones de parametros, repositorio de 0,3 GB), con margen amplio para el tokenizador y el estado recurrente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, T4) es sobradamente suficiente; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer, incluida una Kaggle T4 (fue la GPU usada para entrenar cada semilla en aproximadamente 63 minutos).
- Opciones de despliegue: el modelo se carga con PyTorch 2.4 o superior mas `safetensors` y `tokenizers`, sin `transformers`. La funcion `load_model` del modulo `modeling_hyb_attn3` incluido en el repositorio gestiona la carga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ppl @512 (test FineWeb-Edu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyb_attn3-signed (este modelo) | 21,5M | 512 nativo, 8192 con NTK | 52,92 | Apache 2.0 | Hugging Face |
| hyb_attn3-ntk (release anterior, mismo autor) | 21,5M | 512 nativo, 8192 con NTK | 52,93 | Apache 2.0 | Hugging Face |
| Gated DeltaNet + ShortConv (variante recurrente pura) | misma forma | 512 | 55,69 | no disponible | referencia experimental |
| Softmax attention + NTK (transformer puro) | misma forma | 512 | 57,37 | no disponible | referencia experimental |

Las variantes recurrentes puras y de atencion completa se incluyen como referencias del propio autor, entrenadas con la misma receta y forma, para aislar el efecto de la arquitectura. No se dispone de comparacion con modelos publicos de tamano similar fuera de este conjunto experimental.

## Limitaciones y advertencias

- Es un modelo base entrenado con 131 millones de tokens: no ha recibido ajuste por instrucciones, RLHF ni DPO, por lo que no responde de forma fiable a peticiones conversacionales.
- El autor lo declara explicitamente como modelo de investigacion, no apto para uso downstream.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo con FineWeb-Edu en ingles hereda los sesgos del corpus.
- Riesgo de alucinacion: alto en generacion libre, como corresponde a un modelo de 21,5 millones de parametros con perplejidad en torno a 53 sobre el dominio de entrenamiento.
- Limitacion de idioma: solo ingles; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Limitacion de contexto: la ventana nativa es de 512 tokens; la extension a 8192 depende de NTK scaling en test-time y no se garantiza estabilidad mas alla de ese rango.
- El seguimiento de estado en S3 mas alla de la longitud de entrenamiento es variable entre ejecuciones: de 15 ejecuciones del hibrido con signo, 8 alcanzan al menos 0,9 de exactitud en posiciones 65-256 y el resto cae a 0,62-0,87. En paridad (S2), 13 de 15 alcanzan al menos 0,9.
- El modelo no resuelve S5 (exactitud 0,008, equivalente al azar), ya que requiere mas de una reflexion por token.
- Aprendizaje mas lento de recall asociativo sintetico en comparacion con la variante sin signo, sin diferencia tras entrenamiento prolongado.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas descritas hacen que no sea adecuado para produccion.
- Requiere PyTorch 2.4 o superior y no es compatible con la libreria `transformers`; la carga depende del codigo incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithd/hyb-attn3-signed
- Release anterior (hyb_attn3-ntk): https://huggingface.co/prithd/hyb-attn3-ntk
- Paper Gated DeltaNet (Yang et al., 2412.06464): https://arxiv.org/abs/2412.06464
- Paper sobre transiciones de estado con signo (Grazzi et al., 2411.12537): https://arxiv.org/abs/2411.12537
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

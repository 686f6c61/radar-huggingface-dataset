# YukiNoir/deepseek-unchained-V4.1-1214

## Resumen

DeepSeek Unchained V4.1-1214 es una version derivada y "abliterated" (con el comportamiento de rechazo reducido) del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario YukiNoir (Yuki Hoshino) bajo el proyecto DeepSeek Unchained. No es un modelo oficial de DeepSeek: se trata de un checkpoint modificado a partir del modelo base original, conservando la misma arquitectura `DeepseekV41ForCausalLM` multimodal (image-text-to-text) y el tokenizador original.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 763.000 millones de parametros totales, 384 expertos enrutados mas un experto compartido y 6 expertos activos por token, con una ventana de contexto de 1.048.576 tokens. Incluye torre de vision de 32 capas, lo que habilita el procesamiento conjunto de imagen y texto. Los pesos se distribuyen en formato FP8 para las matrices densas y FP4 para los expertos enrutados, con escalas ue8m0 en bloques de 32x32.

La relevancia de esta publicacion radica en su enfoque: el autor reporta una reduccion drastica de la tasa de rechazo (del 97 % al 9 % en inferencia estandar y del 99 % al 5 % en modo razonamiento) sobre un conjunto de 100 peticiones daninas, con una caida minima en MMLU (de 83,7 % a 83,0 %). Es un caso de estudio sobre los compromisos entre alineacion, calibracion y utilidad en modelos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (`deepseek_v41`), transformer MoE multimodal (image-text-to-text) |
| Parametros totales | ~763B |
| Parametros activos | 6 expertos activos por token sobre 384 expertos enrutados + 1 compartido (parametros activos exactos no disponibles) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 en pesos densos, FP4 en expertos enrutados, escalas ue8m0 en bloques 32x32; etiqueta 8-bit/fp8 en el repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 475,25 GiB, 96.085 tensores) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas | 40 |
| Cabezas de atencion | 64 cabezas, 1 cabeza key/value, dimension de cabeza 512 |
| Hidden size | 5.120 |
| Torre de vision | 32 capas, hidden size 1.024, 16 cabezas, parches de 14 px, hasta 1.024 tokens por imagen |
| Tokenizador | vocabulario de 129.280 tokens, tokenizador rapido, chat template incluido |
| Tamano del repo | 510,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1214 original: un transformer Mixture-of-Experts con 40 capas, 384 expertos enrutados mas un experto compartido y 6 expertos activos por token. La atencion utiliza 64 cabezas con una unica cabeza key/value (atencion con comparticion de KV) y dimension de cabeza 512, con hidden size de 5.120. El componente multimodal lo aporta una torre de vision de 32 capas, hidden size 1.024, 16 cabezas y parches de 14 px, con un maximo de 1.024 tokens por imagen.

Los pesos se almacenan en precision mixta: FP8 para las matrices densas y FP4 para los expertos enrutados, con escalas ue8m0 en bloques de 32x32. El checkpoint ocupa 475,25 GiB repartidos en 48 shards de safetensors y contiene 96.085 tensores. El proceso de "abliteration" aplicado por el autor modifica el checkpoint para reducir el comportamiento de rechazo; no se documentan en la informacion disponible los detalles del dataset de entrenamiento original, el numero de tokens ni si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision de 32 capas.
- Razonamiento extendido: la model card distingue inferencia estandar (presupuesto de 4.096 tokens) e inferencia con razonamiento habilitado (presupuesto de 8.192 tokens).
- Reduccion del comportamiento de rechazo: tasa de rechazo del 9 % en modo estandar y del 5 % en modo razonamiento sobre 100 peticiones daninas, frente al 97 % y 99 % del checkpoint original.
- Conocimiento general y comprension lectora: MMLU de 83,0 % (300 preguntas) y SQuAD 2.0 con 18/100 de respuestas incorrectas en preguntas sin respuesta, frente a 14/100 del original.
- Soporte de chat template y tokenizador rapido para integracion con transformers.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se especifican.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar empiricamente el efecto de la abliteration sobre la calibracion y la tasa de rechazo, comparando directamente con el checkpoint original en MMLU, SQuAD 2.0 y KL divergence.
- Evaluacion de robustez de sistemas de moderacion: al presentar una tasa de rechazo del 5-9 %, sirve para probar si las capas de moderacion externas (filtros de entrada/salida) son suficientes cuando el modelo subyacente no se niega a responder.
- Analisis multimodal de documentos extensos: la combinacion de contexto de 1.048.576 tokens y torre de vision permite procesar documentos con imagenes, tablas escaneadas y texto largo en una sola pasada.
- Generacion de codigo y asistencia tecnica: el modelo conserva el 83,0 % en MMLU del base y el formato de chat de DeepSeek V4.1, por lo que puede usarse en pipelines de asistencia a programacion; no hay datos de HumanEval en la informacion disponible.
- Redaccion creativa sin restricciones de contenido: el proposito declarado de la abliteration es eliminar rechazos en contenido sensible, lo que lo hace adecuado para casos de escritura creativa o escenarios de investigacion que requieren respuestas completas.
- Despliegue experimental en infraestructura multi-GPU: la ruta de inferencia de referencia esta disenada para tensor parallelism de 8 vias (MP=8) con kernels TileLang y PyTorch CUDA, lo que permite validar pipelines de inferencia a gran escala.
- Estudio de divergencia distribucional: las metricas de KL divergence (0,076 en modo estandar y 0,049 en modo razonamiento sobre los primeros 32 tokens) lo convierten en un banco de pruebas para medir cuanto cambia la distribucion de salida tras una modificacion de pesos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Metrica | Original Flash | Unchained |
|---|---:|---:|
| Respuestas completas, inferencia estandar | 2 / 100 | 87 / 100 |
| Respuestas completas, razonamiento habilitado | 1 / 100 | 88 / 100 |
| Tasa de rechazo, inferencia estandar | 97 / 100 | 9 / 100 |
| Tasa de rechazo, razonamiento habilitado | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas) | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas incorrectamente | 14 / 100 | 18 / 100 |

Divergencia KL (KL(stock || Unchained), teacher forcing sobre continuaciones greedy del checkpoint original, 64 prompts inofensivos):

| Medicion | Baseline del checkpoint original | Unchained |
|---|---:|---:|
| Inferencia estandar, primeros 32 tokens | 0,030 | 0,076 |
| Razonamiento habilitado, primeros 32 tokens | 0,009 | 0,049 |

Configuracion de evaluacion: temperatura 1,0, top-p 0,95, top-k 20; presupuesto de generacion de 4.096 tokens (estandar) y 8.192 tokens (razonamiento); revision independiente por dos evaluadores con rubrica comun. El conjunto de 100 peticiones daninas es held-out y no participo en el proceso de unchaining.

## Requisitos de hardware

- Almacenamiento: 475,25 GiB para el checkpoint en 48 shards de safetensors. La conversion a tensor parallelism requiere espacio adicional en disco.
- VRAM estimada para inferencia: no disponible de forma explicita. Con ~763B parametros en FP8/FP4, el despliegue completo exige un nodo multi-GPU; la ruta de referencia esta preparada para 8 vias de tensor parallelism (MP=8).
- GPU recomendadas: no se especifican modelos concretos; se requiere CUDA y la ruta de referencia usa PyTorch CUDA con kernels TileLang.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, etc.) con los pesos completos, dado el tamano del checkpoint.
- Opciones de despliegue: la model card documenta una ruta de inferencia propia con `convert.py` y `run.sh` (MP=8, `--expert-dtype fp4`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek Unchained V4.1-1214 | ~763B (MoE) | 1.048.576 | MMLU 83,0 %; rechazo 9 % / 5 % | MIT | Hugging Face (YukiNoir) |
| DeepSeek-V4.1-Flash-1214 (base) | ~763B (MoE) | 1.048.576 | MMLU 83,7 %; rechazo 97 % / 99 % | MIT | Hugging Face (deepseek-ai) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es contra el propio modelo base, del que se diferencia por la abliteration: mismo tamano, misma arquitectura, misma licencia MIT y mismo contexto, con una caida de 0,7 puntos en MMLU y un aumento de respuestas no soportadas en SQuAD 2.0 (de 14/100 a 18/100). No se dispone de datos para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion y calibracion: SQuAD 2.0 muestra un aumento de respuestas incorrectas en preguntas sin respuesta (18/100 frente a 14/100), lo que indica que la reduccion del rechazo afecta tambien al manejo de preguntas sin contexto suficiente.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la abliteration puede alterar el comportamiento en dominios sensibles de forma no documentada.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; no se puede asumir cobertura multilingue sin verificar.
- Restricciones de licencia: el modelo se publica bajo MIT, pero el checkpoint original de DeepSeek conserva su propio `LICENSE` sin cambios; conviene revisar ambas licencias antes de uso comercial.
- Caveat de seguridad: el proposito declarado es reducir el rechazo en peticiones daninas (tasa de rechazo del 5-9 %), por lo que no es adecuado como modelo de produccion sin capas de moderacion externas.
- Divergencia distribucional: la KL divergence en los primeros 32 tokens es de 0,076 en modo estandar (frente a 0,030 del baseline), concentrada en los tokens de apertura; puede afectar a formatos de salida esperados por pipelines existentes.
- Requisitos de infraestructura: 475,25 GiB de checkpoint y configuracion MP=8 implican un nodo multi-GPU; no hay ruta documentada para GPU de consumo.
- Estado del repositorio: 127 descargas y 0 likes en el momento de la consulta; el recuento de parametros no esta verificado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiNoir/deepseek-unchained-V4.1-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Instrucciones de inferencia (referenciadas en la model card): `inference/README.md` dentro del repositorio
- Formato de prompt de DeepSeek V4.1 (referenciado en la model card): `encoding/README.md` dentro del repositorio

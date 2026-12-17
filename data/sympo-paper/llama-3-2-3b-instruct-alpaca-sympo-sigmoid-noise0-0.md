# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.0

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.0 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un checkpoint SFT previo del mismo autor (Llama-3.2-3B-Instruct-Alpaca-SFT) y se entrena con SymPO, una variante de optimizacion de preferencias basada en perdidas simetricas, usando la funcion de perdida sigmoide con beta 0.1 y sin ruido de etiquetas (condicion de control del estudio).

Se trata de un transformer decoder-only de 3.212.749.824 parametros (3,2B) con contexto heredado de la familia Llama 3.2, pensado para generacion de texto conversacional en ingles y con soporte de plantilla de chat Llama 3. Se publica principalmente como artefacto de investigacion para reproducir los experimentos del paper sobre robustez frente a preferencias ruidosas; su interes practico es limitado frente a los modelos instruct oficiales, pero resulta relevante para quien investigue optimizacion de politicas con datos de preferencia imperfectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; heredada de Llama 3.2 3B Instruct (128k tokens segun la familia base) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatibles con cuantizacion estandar via llama.cpp/GGUF, no verificada por el autor) |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas; la familia base esta orientada a ingles y multilingue limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde el checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT. Sobre esa base se aplica SymPO con perdida sigmoide, beta = 0.1 y recorte de recompensa implicita (beta * log(pi/pi_ref)) al intervalo [-20, 20]. El entrenamiento usa los datos de comparacion de Alpaca de GPT-4-LLM (`comparison_data_v2.json`): para cada instruccion Alpaca se toman las respuestas de tres modelos puntuadas por GPT-4, se forma un par preferencia con la mejor y la peor respuesta (descartando empates) y se reservan 2.000 prompts como test. En esta variante concreta no se inyecta ruido de etiquetas (noise 0.0), por lo que sirve como linea base del estudio.

Hiperparametros declarados: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 tokens y longitud maxima de prompt 256 tokens, precision bfloat16 y semilla 0. El tokenizador conserva la plantilla de chat de Llama 3 con la que se entreno el modelo. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; la contribucion tecnica del trabajo es la formulacion de la perdida simetrica para optimizacion de politicas con preferencias ruidosas.

## Capacidades

- Generacion de texto conversacional en formato chat mediante la plantilla de Llama 3.
- Razonamiento basico y respuesta a instrucciones heredados de Llama-3.2-3B-Instruct y del SFT sobre Alpaca.
- Generacion de codigo y matematicas a nivel de un modelo de 3B, sin datos especificos publicados.
- Soporte de tool calling / function calling: no documentado en la model card (la familia Llama 3.1/3.2 Instruct lo soporta, pero no se verifica en este ajuste).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no declaradas; el entrenamiento con datos Alpaca es predominantemente en ingles.
- Modo de razonamiento con etiquetas think: no disponible en esta variante.
- Vision y audio: no soportados (modelo solo de texto).

## Casos de uso

- Reproduccion de experimentos de investigacion: el modelo es la condicion sin ruido de etiquetas del paper de SymPO, por lo que se usaria como referencia para comparar frente a variantes con ruido inyectado y medir robustez de la perdida sigmoide.
- Evaluacion de metodos de optimizacion de preferencias: sirve para validar implementaciones de SymPO y DPO sobre el split de test de 2.000 prompts de Alpaca, comparando curvas de recompensa implicita y win rate.
- Generacion de respuestas cortas en ingles: con max length de 512 tokens, es adecuado para tareas de respuesta a instrucciones breves en pipelines de prototipado.
- Chatbot experimental de bajo coste: al ser un modelo de 3B en bfloat16 (unos 6,4 GB de pesos), puede desplegarse en una GPU consumer para demos internas de conversacion.
- Destilacion o generacion de datos sinteticos: util para producir pares de respuestas sobre instrucciones Alpaca que alimenten otros experimentos de preferencias.
- Estudio de sesgos y alucinacion en ajustes de preferencia: al estar entrenado con datos GPT-4-LLM, permite analizar como la optimizacion de preferencias afecta a la fidelidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de win rate frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV (en torno a 8-10 GB para contextos moderados).
- En cuantizacion de 8 bits: unos 3,5-4 GB; en 4 bits: unos 2-2,5 GB (estimaciones estandar para un modelo de 3,2B, no verificadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o cualquier GPU con 16 GB o mas para bfloat16 sin cuantizar.
- Cabe en GPU consumer: si, en RTX 4090, RTX 4080, RTX 3090 y, con cuantizacion 4/8 bits, en RTX 3060 12GB o incluso GPUs de 8 GB.
- Opciones de despliegue: transformers (soporte oficial declarado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque no estan verificados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.0 | 3,2B | no disponible (familia base 128k) | llama3.2 | Hugging Face (sympo-paper) | Ajuste de investigacion con SymPO sin ruido |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (Meta) | Modelo instruct oficial, referencia de calidad |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,2B | no disponible | llama3.2 | Hugging Face | Checkpoint SFT previo del que parte este modelo |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa abierta de tamano similar con licencia permisiva |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: publicado para reproducir el paper de SymPO, sin evaluacion exhaustiva de calidad ni benchmarks.
- Entrenado con datos Alpaca y puntuaciones de GPT-4, lo que puede introducir sesgos del modelo evaluador y del dataset original.
- Riesgo de alucinacion propio de un modelo de 3B sin alineamiento adicional mas alla del SFT y la optimizacion de preferencias.
- Longitud maxima de entrenamiento de 512 tokens (prompt 256), por lo que el rendimiento en contextos largos no esta garantizado aunque la arquitectura base lo permita.
- Idiomas no declarados; el entrenamiento es predominantemente en ingles.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribucion, politica de uso aceptable) y restricciones para empresas con mas de 700 millones de usuarios mensuales.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM

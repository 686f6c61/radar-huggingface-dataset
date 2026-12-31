# Ternarycore/Qwen3-0.6B-W1.58A8-Yoruba-Hausa-Igbo

## Resumen

Qwen3-0.6B-W1.58A8-Yoruba-Hausa-Igbo es un modelo de lenguaje experimental publicado por Ternarycore que aplica cuantizacion ternaria (pesos de 1,58 bits y activaciones de 8 bits) sobre el modelo base Qwen3-0.6B, con destilacion especifica para yoruba, hausa e igbo. La propuesta combina dos lineas de investigacion: la cuantizacion extrema tipo BitNet b1.58, que reduce los pesos de las capas lineales a valores {-1, 0, +1}, y la destilacion de conocimiento desde un profesor en precision completa afinado en lenguas africanas de bajos recursos.

El modelo tiene 751.775.940 parametros totales y una ventana de contexto que hereda de la arquitectura Qwen3-0.6B. Su relevancia actual es metodologica: demuestra que es posible comprimir un transformer de 28 bloques a pesos ternarios manteniendo la capacidad de comprension (clasificacion tematica) cerca del profesor, aunque la calidad de traduccion cae aproximadamente a la mitad. Es una publicacion de investigacion, no un modelo listo para produccion, y esta pensado para estudiar representaciones de lenguas africanas en regimenes de baja precision.

La licencia es Apache-2.0, lo que facilita su reutilizacion y estudio, y el repositorio incluye el codigo de carga (`ternary_load.py`), el codigo de entrenamiento y los resultados de evaluacion sin procesar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con cuantizacion ternaria en capas lineales y SubLN adicional |
| Parametros totales | 751.775.940 (de los cuales 440M en matrices ternarias) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | Pesos ternarios {-1, 0, +1} con escala fp32 por matriz; activaciones int8 por token (absmax/127) |
| Idiomas soportados | Yoruba (yo), hausa (ha), igbo (ig), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` con `weight_ternary` int8 y `weight_scale` fp32); carga mediante `ternary_load.py` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 28 bloques. Todas las capas lineales de esos bloques (q/k/v/o y gate/up/down, 196 matrices que suman 440M pesos) se sustituyen por matrices ternarias con una escala absmean fp32 por matriz, siguiendo el esquema BitNet b1.58. Las embeddings, `lm_head` y las normalizaciones permanecen en fp16. Se anade un SubLN (RMSNorm extra) antes de `o_proj` y `down_proj`, en la colocacion propuesta por BitNet y BitDistill. Las activaciones se cuantizan a int8 por token en tiempo de ejecucion.

El entrenamiento se desarrollo en tres fases sobre una unica RTX 5070 Ti: primero, un profesor Qwen3-0.6B en precision completa con preentrenamiento continuado sobre 50M tokens de FineWeb-2 (yoruba 30%, hausa 25%, igbo 25%) mas FineWeb-Edu (20%); despues, un calentamiento del estudiante ternario con 100M tokens de perdida de modelado de lenguaje sobre FineWeb-2 yor/hau/ibo (55%) y FineWeb-Edu (45%); finalmente, destilacion sobre 30M tokens con una perdida combinada de 0,5 CE + 0,5 logit KD (tau = 2) y learning rate 5e-5. El profesor no se publica. La innovacion principal es la aplicacion de destilacion ternaria a lenguas africanas de bajos recursos, algo poco explorado en la literatura.

## Capacidades

- Generacion de texto autoregresiva en yoruba, hausa, igbo e ingles.
- Comprension de texto: clasificacion tematica (topic classification) con precision cercana al profesor en precision completa.
- Modelado de lenguaje: perdida de LM en datos retenidos claramente inferior a la del Qwen3-0.6B base en los tres idiomas objetivo.
- Traduccion X-a-ingles e ingles-a-X, aunque con calidad debil (chrF en torno a 9-13).
- Capacidades multilingues limitadas a los cuatro idiomas indicados.
- No esta afinado para instrucciones: no dispone de modo de razonamiento explicito ni de etiquetas think activas en el uso descrito.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- Investigacion sobre cuantizacion extrema en lenguas de bajos recursos: el modelo sirve como banco de pruebas para comparar pesos ternarios frente a fp16 en tareas de comprension, con resultados reproducibles en `eval/`.
- Clasificacion tematica de noticias en yoruba, hausa e igbo: mediante una sonda lineal sobre las representaciones del modelo (como en MasakhaNEWS), puede etiquetar articulos por tema con precision del 82-87%.
- Estudio de representaciones multilingues: analizar como un modelo ternario de 0,6B preserva la informacion linguistica de lenguas africanas en comparacion con su profesor en precision completa.
- Experimentos de destilacion de conocimiento: reutilizar el pipeline (`training/`) para destilar otros modelos pequenos a regimenes de 1,58 bits con datos de FineWeb-2.
- Prototipado de generacion de texto en yoruba, hausa o igbo para tareas de bajo riesgo donde la calidad gramatical no sea critica (por ejemplo, completado de frases o generacion de borradores).
- Validacion de kernels y rutinas de carga ternaria: el script `ternary_load.py` y la comprobacion de ida y vuelta (`roundtrip.json`) permiten verificar la fidelidad de la cuantizacion en entornos de investigacion.
- Evaluacion comparativa de modelos base frente a variantes comprimidas: usar los datos de perdida de LM retenida para cuantificar el coste de la ternarizacion.

## Benchmarks y rendimiento

| Tarea | Yoruba | Hausa | Igbo |
|---|---|---|---|
| MasakhaNEWS topic accuracy (sonda lineal), ternario | 86,9% | 83,8% | 82,6% |
| MasakhaNEWS, profesor FP | 84,9% | 84,6% | 88,2% |
| MasakhaNEWS, Qwen3-0.6B base | 82,7% | 80,9% | 84,1% |
| FLORES+ chrF, X-a-ingles, ternario | 9,5 | 9,8 | 8,6 |
| FLORES+ chrF, X-a-ingles, profesor FP | 21,1 | 22,0 | 19,5 |
| FLORES+ chrF, ingles-a-X, ternario | 9,3 | 13,0 | 12,7 |
| FLORES+ chrF, ingles-a-X, profesor FP | 9,5 | 18,2 | 15,5 |
| Perdida de LM en datos retenidos (FineWeb-2), ternario | 2,23 | 2,59 | 2,00 |
| Perdida de LM en datos retenidos, profesor FP | 2,26 | 2,68 | 2,02 |
| Perdida de LM en datos retenidos, Qwen3-0.6B base | 4,23 | 5,20 | 4,14 |

AfriMMLU y AfriXNLI se midieron (`eval/lang_*.json`), pero los tres modelos (base, profesor y ternario) puntuan al nivel del azar, por lo que esos numeros no discriminan entre ellos. La comprobacion de ida y vuelta frente al checkpoint de entrenamiento (`roundtrip.json`) reporta una perdida de siguiente token de 3,903 frente a 3,902 en texto en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,1 GB en disco; con pesos ternarios almacenados como int8 mas escalas fp32 y embeddings/lm_head en fp16, la huella en memoria es del orden de 1-2 GB, adecuada para GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una RTX 5070 Ti. Para inferencia no se requiere hardware de datacenter.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes.
- Opciones de despliegue: la carga documentada es mediante `ternary_load.py` con cuantizacion simulada en PyTorch (no es un kernel rapido). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Al usar cuantizacion simulada en PyTorch, el rendimiento sera inferior al de un kernel nativo ternario.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-W1.58A8-Yoruba-Hausa-Igbo | 751M | Ternaria (1,58 bits) | no disponible | Apache-2.0 | Hugging Face |
| Qwen3-0.6B (base) | ~600M | fp16/bf16 | no disponible | Apache-2.0 | Hugging Face |
| Qwen3-0.6B profesor (no publicado) | ~600M | fp16 | no disponible | no disponible | No publicado |
| BitNet b1.58 (referencia metodologica) | no disponible | Ternaria (1,58 bits) | no disponible | no disponible | Paper |

Frente a Qwen3-0.6B base, el modelo ternario mejora la perdida de LM en los tres idiomas (por ejemplo, 2,23 frente a 4,23 en yoruba) gracias al preentrenamiento continuado y la destilacion, pero queda por debajo de su profesor en traduccion. Frente a BitNet b1.58, comparte el esquema de pesos ternarios y el SubLN, aunque aqui se aplica a un modelo pequeno y a lenguas africanas concretas.

## Limitaciones y advertencias

- Modelo de 0,6B: la generacion y la traduccion son debiles; el chrF de traduccion cae aproximadamente a la mitad respecto al profesor.
- No esta afinado para instrucciones, por lo que no responde de forma fiable a prompts conversacionales ni a formatos de chat.
- No se ha evaluado para seguridad ni sesgos; no hay datos sobre sesgos conocidos.
- La cuantizacion ternaria se carga con cuantizacion simulada en PyTorch, no con un kernel optimizado, lo que limita el rendimiento en produccion.
- El profesor en precision completa no se ha publicado, lo que dificulta reproducir exactamente la destilacion.
- AfriMMLU y AfriXNLI no discriminan entre modelos (puntuaciones al azar), por lo que la evaluacion de capacidades complejas es limitada.
- Cobertura linguistica restringida a yoruba, hausa, igbo e ingles; no se documenta comportamiento en otras lenguas.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental y la falta de evaluacion de seguridad desaconsejan su despliegue en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternarycore/Qwen3-0.6B-W1.58A8-Yoruba-Hausa-Igbo
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Perfil del autor: https://huggingface.co/Ternarycore

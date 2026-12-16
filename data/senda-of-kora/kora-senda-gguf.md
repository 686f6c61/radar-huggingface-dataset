# senda-of-kora/kora-senda-gguf

## Resumen

Kora es una familia de adaptadores LoRA publicados en formato GGUF sobre los modelos Qwen2.5-Instruct (0.5B, 1.5B y 3B), desarrollada por el usuario senda-of-kora y afinada para narrativa interactiva en español. El modelo recibe un plan estructurado (Apertura / Lugar / Conflicto / Giro / Rumbo) y devuelve una escena de 110-145 palabras junto con 2-3 opciones numeradas para que el lector elija el rumbo de la historia.

El proyecto esta disenado para ejecutarse offline en Android mediante llama.cpp con cuantizacion Q4_K_M, lo que lo hace adecuado para moviles de gama baja y media. El repositorio incluye tres tamanos de modelo (0.5B, 1.5B y 3B), datasets de entrenamiento en JSONL y las bases Qwen2.5 en safetensors para permitir reentrenamientos sin dependencias externas.

La relevancia actual del modelo radica en su enfoque especializado: en lugar de competir en capacidades generales, resuelve un problema concreto (generacion de ficcion interactiva en espanol con estructura de plan y opciones de continuacion) en dispositivos con recursos muy limitados, con licencia Apache-2.0 y con trazabilidad completa del pipeline de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Instruct) con adaptadores LoRA |
| Parametros totales | 0.5B, 1.5B y 3B segun la variante (heredados de la base Qwen2.5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (inferencia) y safetensors (bases incluidas en `bases/`) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA sobre la familia Qwen2.5-Instruct en tres escalas: 0.5B, 1.5B y 3B. La tarea de entrenamiento es la generacion de escenas narrativas en espanol a partir de un plan estructurado con cinco componentes (Apertura, Lugar, Conflicto, Giro y Rumbo), produciendo prosa de 110-145 palabras y 2-3 opciones numeradas.

El historial de versiones documenta un proceso de depuracion del dataset: la v4 tenia un techo de diversidad con solo 24 ganchos unicos; la v5-corregido uso 1215 escenas con diversidad total, cero repeticiones y correccion de 96 filas con mezcla de idiomas (Spanglish). La v7 amplio a 594 ejemplos single y 387 sesiones multi-turno (1085 turnos) con sesgo hacia ingles del 30% y deduplicacion auditada. El gate de evaluacion (juez qwen4 independiente) mostro que la estructura mejoraba (j2 7.82 frente a 6.2) pero la prosa degradaba (j1 3.29 frente a 4.57), por lo que v7 no se reentreno. El cuello del proyecto se identifica como la calidad literaria del productor, no el pipeline.

## Capacidades

- Generacion de narrativa interactiva en espanol a partir de planes estructurados.
- Produccion de escenas de 110-145 palabras con opciones numeradas de continuacion.
- Soporte multi-turno con contexto previo (documentado en el dataset v7 multi).
- Capacidad conversacional en espanol e ingles.
- Formato de contrato v6-format con etiquetas `[ESCENARIO:]` y `[PERSONAJE:]` (gate de formato 30/30 en v6).
- Ejecucion offline en Android mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Ficcion interactiva en movil: el modelo genera escenas de 110-145 palabras y opciones numeradas que la app presenta al lector, permitiendo ramificaciones narrativas sin conexion a red en dispositivos de gama baja con 2-3 GB de RAM libre (variante 0.5B).
- Motor de historias en videojuegos narrativos: integrado en un bucle de juego que envia un plan (Apertura/Lugar/Conflicto/Giro/Rumbo) y recibe la escena y las opciones, con latencia baja al ejecutarse en local con llama.cpp.
- Prototipado de aventuras conversacionales: desarrolladores pueden iterar sobre planes y prompts sin coste de API, usando la variante 1.5B en portatiles o moviles de gama media-alta.
- Generacion de contenido educativo en espanol: el modelo puede producir microrelatos estructurados con opciones para ejercicios de comprension lectora o escritura creativa.
- Experimentacion con LoRA sobre Qwen2.5: el repositorio incluye bases en safetensors y datasets en JSONL, lo que permite reproducir o extender el afinado para otras tareas narrativas.
- Evaluacion de pipelines de datos sinteticos: los datasets v4, v5, v6 y v7 con sus metricas de gate (j1/j2) sirven como referencia para estudiar el impacto de la diversidad y la deduplicacion en la calidad de la prosa.
- Despliegue en entornos sin conectividad: aplicaciones de lectura o entretenimiento en zonas rurales o dispositivos aislados donde no hay acceso a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas internas de evaluacion (gate B con juez qwen4 independiente):

| Version | Estructura (j2) | Prosa (j1) | Decision |
|---|---|---|---|
| v5-corregido | 6.2 | 4.57 | Version vigente en la app |
| v6-format | ~v5 | ~v5 | Gate de formato 30/30, no promovido |
| v7 | 7.82 | 3.29 | Estructura PASS, prosa FAIL, no reentrenado |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en Q4_K_M: ~0.55 GB pico para 0.5B (fichero de 379 MB), ~1.1 GB pico para 1.5B (fichero de 940 MB) y ~1.9 GB de fichero para 3B (pico pendiente de medicion en dispositivo).
- GPU recomendadas: no se especifican; el diseno apunta a CPU en Android.
- Cabe en moviles de gama baja con 2-3 GB libres (0.5B) y en gama media-alta con 4 GB o mas libres (1.5B).
- Opciones de despliegue: llama.cpp (formato GGUF, cuantizacion Q4_K_M). No se documentan vLLM, Ollama ni TGI.
- Throughput documentado del pipeline de generacion de datos (no del modelo en inferencia): ~147 tokens/s con paralelismo 15 en el test de carga sostenida del productor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kora (senda-of-kora) | 0.5B / 1.5B / 3B | No disponible | Narrativa interactiva ES con plan estructurado | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-0.5B-Instruct | 0.5B | No disponible | Instrucciones generales multilingues | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | No disponible | Instrucciones generales multilingues | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | No disponible | Instrucciones generales multilingues | Apache-2.0 | Hugging Face |

Kora se diferencia de las bases Qwen2.5 por el afinado LoRA especifico para narrativa en espanol con contrato de plan y opciones, a costa de renunciar a la generalidad de las bases.

## Limitaciones y advertencias

- La calidad de la prosa es el cuello de botella documentado: el gate B de v7 reporta j1 3.29, por debajo del umbral de 5.57, y el autor lo atribuye al productor de datos.
- El modelo esta especializado en una tarea muy concreta (escenas de 110-145 palabras con opciones); no es adecuado para generacion general, codigo, matematicas ni razonamiento complejo.
- La variante 3B no tiene medicion de pico de RAM en dispositivo y su promocion a la app esta pendiente.
- El catalogo de la app apunta solo a v5; v6 y v7 no estan promovidos.
- Riesgo de alucinacion y de deriva de formato fuera del contrato v6-format; el gate de formato en v5 era 9/8/0 frente a 30/30 en v6.
- El dataset es sintetico y de dominio especifico; no hay garantia de cobertura de temas fuera de la narrativa interactiva.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado debe revisarse por posibles sesgos o contenido inapropiado, especialmente en contextos infantiles (el autor menciona revision humana pendiente en P9).
- El tamano del repo (18.7 GB) incluye bases safetensors y datasets, no solo los GGUF de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/senda-of-kora/kora-senda-gguf
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp

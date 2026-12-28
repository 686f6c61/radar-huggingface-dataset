# y0f/huci

## Resumen

huci es un fine-tune de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario y0f, orientado a mantener una sola persona en conversaciones cortas. El modelo tiene 134,5 millones de parametros y una arquitectura decoder de tipo Llama con 30 capas, tamano oculto de 576 y 9 cabezas de atencion (3 de key/value), segun los metadatos de la model card.

Su rasgo diferencial no es el rendimiento, sino el entorno de ejecucion para el que se distribuye: el repositorio incluye una carpeta `shader/` con los pesos en float16 little-endian y un `model.json` con desplazamientos, formas y puntuaciones de referencia, pensados para un runtime que evalua el modelo integramente en fragment shaders (WebGL). Es relevante ahora como ejemplo de inferencia de un LLM pequeno dentro de la GPU del navegador, sin backend de servidor, y como caso de estudio de fine-tuning completo de un modelo de 135M con datos sinteticos.

El modelo esta entrenado solo en ingles, con respuestas de una o dos frases, y no ofrece datos sobre licencia ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de tipo Llama, 30 capas, hidden size 576, 9 cabezas de atencion (3 cabezas key/value) |
| Parametros totales | 134.515.008 (134,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos del runtime shader se distribuyen en float16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria transformers) y float16 little-endian en `shader/weights-0.bin` a `weights-2.bin` |

Datos adicionales: tokenizador byte-level BPE con 49.152 piezas, sin cambios respecto al modelo base; tamano del repositorio de 0,5 GB; pipeline de text-generation; etiquetas del Hub: shader, webgl, persona, conversational; compatible con text-generation-inference y endpoints_compatible.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder de tipo Llama con 30 capas, dimension oculta de 576, 9 cabezas de atencion agrupadas en 3 cabezas key/value (GQA) y tokenizador byte-level BPE de 49.152 piezas. Se realizo un fine-tune completo (no LoRA) durante 3 epocas, con batch de 32, optimizador AdamW, learning rate 1e-4 con decaimiento coseno y precision bfloat16.

Los datos de entrenamiento son 6.558 conversaciones sinteticas, de las cuales 218 quedaron reservadas como conjunto de evaluacion. No se indica el numero de tokens totales, la composicion del dataset ni si hubo etapas de RLHF o DPO. El formato de chat es ChatML (etiquetas im_start y im_end) sin mensaje de sistema. La innovacion practica del proyecto es la distribucion de pesos en `shader/`: tensores en float16 con un `model.json` que documenta tamanos, offsets, formas y puntuaciones de referencia para validar una implementacion del runtime en fragment shaders, lo que permite ejecutar la inferencia dentro de la GPU del navegador via WebGL.

## Capacidades

- Generacion de texto conversacional en turnos cortos, con respuestas tipicas de una o dos frases.
- Mantenimiento de una persona fija definida en el fine-tune (etiqueta persona), sin mensaje de sistema.
- Formato de chat ChatML con etiquetas im_start e im_end.
- Inferencia integra en fragment shaders mediante los pesos en float16 y el `model.json` del directorio `shader/`.
- Uso con la libreria transformers, con text-generation-inference y con endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingue: el modelo esta entrenado solo en ingles.

## Casos de uso

- Demo conversacional en navegador: el modelo puede cargarse en un runtime WebGL de fragment shaders sin servidor ni API externa, usando los binarios float16 de `shader/`, para prototipos de chatbot que corren integramente en el cliente.
- Personaje o asistente con personalidad fija: al estar ajustado con una persona unica y sin mensaje de sistema, encaja en widgets de chat con respuestas breves donde no se requiere configuracion de prompt de sistema.
- Pruebas de infraestructura de inferencia en GPU de cliente: sirve para validar pipelines de carga de pesos, tokenizacion BPE y decodificacion en entornos WebGL, comparando las salidas con las puntuaciones de referencia de `model.json`.
- Educacion e investigacion sobre fine-tuning: con 135M de parametros y un fine-tune completo reproducible (3 epocas, batch 32, AdamW), es un caso practico para estudiar el efecto de datos sinteticos en un modelo pequeno.
- Generacion de respuestas cortas en entornos con recursos minimos: su tamano permite ejecutarlo en CPU o en GPU de gama baja para tareas de texto de una o dos frases, como etiquetado breve o respuestas plantilla.
- Base para experimentos de destilacion o ajuste posterior: al ser un modelo de 134,5M con tokenizador estandar de SmolLM2, puede servir como punto de partida de nuevos fine-tunes en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona 218 conversaciones sinteticas reservadas como conjunto de evaluacion y puntuaciones de referencia en `model.json` para comprobar implementaciones del runtime, sin valores numericos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 270 MB para los pesos (134,5M parametros x 2 bytes), mas la memoria del contexto y del runtime; el peso del repositorio es de 0,5 GB.
- En cuantizacion de 8 bits o 4 bits el modelo ocuparia del orden de 135 MB o 70 MB respectivamente, aunque no se distribuyen pesos cuantizados en la informacion disponible.
- GPU recomendadas: cualquier GPU con soporte WebGL para el runtime de fragment shaders; no se especifican modelos concretos como A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en iGPU con soporte WebGL, dado el tamano de 135M de parametros.
- Opciones de despliegue: transformers, text-generation-inference, endpoints compatibles con la API de Hugging Face y el runtime propio de fragment shaders del repositorio github.com/y0f/huci.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| y0f/huci | 134,5M | No disponible | Ingles | No disponible | Hugging Face y runtime shader |
| HuggingFaceTB/SmolLM2-135M-Instruct (base) | 135M | No disponible en la informacion | Ingles | No disponible en la informacion | Hugging Face |
| Alternativas de ~135M (p. ej. Qwen2.5-0.5B o Llama-3.2-1B) | Mayores (0,5B y 1B) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |

La unica comparacion directa documentada es con su modelo base SmolLM2-135M-Instruct: misma arquitectura y tokenizador, con la diferencia del fine-tune de persona y la distribucion de pesos para fragment shaders. No hay datos de rendimiento comparado en la informacion disponible.

## Limitaciones y advertencias

- Una sola persona: el modelo esta ajustado para un unico personaje y no admite configuracion de personalidad mediante mensaje de sistema.
- Respuestas de una o dos frases: no es adecuado para generacion larga ni documentos extensos.
- Solo ingles: no hay soporte multilingue documentado.
- Fiabilidad baja en hechos y aritmetica, segun la propia model card.
- Debil seguimiento de turnos anteriores: el contexto conversacional multiple es poco fiable.
- Riesgo de alucinacion alto por el tamano del modelo (135M) y por el entrenamiento con datos sinteticos.
- Licencia no disponible: antes de un uso comercial es necesario confirmar los terminos en el repositorio, ya que el Hub no declara licencia.
- Longitud de contexto no documentada: no se puede planificar el truncado de conversaciones sin verificarla en la configuracion del modelo.
- Modelo orientado a un runtime WebGL concreto; fuera de ese entorno o del uso con transformers, el formato de pesos de `shader/` requiere una implementacion propia.
- Sin datos publicados de benchmarks ni de evaluacion cuantitativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y0f/huci
- Repositorio del runtime de fragment shaders: https://github.com/y0f/huci
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct

# xjoker233/Muse-Glimmer-1.5-30B-Uncensored-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-oQ4e es una cuantizacion MLX de precision mixta en formato `oQ4e` (cuantizacion dinamica universal de oMLX con pesos calibrados por imatrix) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado del modelo denso multimodal Muse-Glimmer-1.5-30B de Meta (29,6B parametros). El modelo base es un transformer denso con arquitectura de atencion hibrida 3:1 que combina ventanas deslizantes de 2048 tokens con atencion completa, y una longitud de contexto declarada de 1.048.576 tokens.

Esta version concreta esta optimizada para Apple Silicon (Macs con 32 GB o 64 GB o mas de memoria unificada) y para agentes de programacion locales. El autor es xjoker233, que aplica una cuantizacion de 4 bits afín (`group_size=64`) con proteccion de mayor precision (6 y 8 bits) en capas sensibles como `lm_head`, `embed_tokens` y las proyecciones de atencion completa, calibrada sobre 128 muestras de 512 tokens del dataset `oqe_code_multilingual`.

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B en hardware de consumo Apple con velocidades de decodificacion de 50-72 tokens por segundo cuando se combina con el asistente de decodificacion especulativa DFlash-2, manteniendo la ventana de contexto de mas de un millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con atencion hibrida 3:1 (sliding-window de 2048 + atencion completa) |
| Parametros totales | 29,6B (modelo base denso; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | oQ4e (4-bit afín, group_size=64, con capas protegidas a 6/8 bits); variante hermana oQ5e disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta a la politica de uso upstream de Muse-Glimmer) |
| Formato de pesos | MLX safetensors (libreria `mlx`); tamano del repo 20,6 GB |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 29,6B parametros con capacidad multimodal (pipeline `image-text-to-text`). Su mecanismo de atencion es hibrido con proporcion 3:1: tres capas de atencion con ventana deslizante de 2048 tokens por cada capa de atencion completa, lo que permite sostener un contexto declarado de 1.048.576 tokens con un coste computacional controlado. La model card menciona un modo de razonamiento configurable mediante `reasoning_effort` (`low`, `high`, `xhigh`), lo que sugiere un entrenamiento con fases de razonamiento extendido, aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion `oQ4e` de oMLX aplica cuantizacion afín dinamica de 4 bits con pesos calibrados por imatrix sobre 128 muestras de 512 tokens del dataset `oqe_code_multilingual`, con el informe de calibracion incluido en `oq_imatrix_report.json`. Las capas mas sensibles (`lm_head`, `embed_tokens` y todas las proyecciones de atencion completa) se mantienen a 6 u 8 bits para preservar la fidelidad. La decodificacion especulativa se delega en el asistente DFlash-2 de Meta, que segun el autor ofrece una aceleracion sin perdida de 2,5x a 3,5x en Apple Silicon.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Generacion de codigo y tareas de programacion multiarchivo, con ajuste de esfuerzo de razonamiento (`reasoning_effort`: `low`, `high`, `xhigh`).
- Soporte de tool calling y salida estructurada en JSON (la model card reporta velocidades de decodificacion superiores en cargas de trabajo de tool calls).
- Flujos agenticos de multiples pasos, orientados a agentes de programacion locales.
- Modo de razonamiento extendido mediante etiquetas think gestionadas por el chat template.
- Modelo "uncensored": el ajuste del modelo base elimina o relaja las restricciones de contenido del modelo original.
- Multilingue: no se detalla la lista de idiomas, pero la calibracion usa un dataset llamado `oqe_code_multilingual`.

## Casos de uso

- Agentes de programacion locales en Mac: el modelo se integra en oMLX con DFlash-2 para tareas de edicion y generacion de codigo multiarchivo, aprovechando la ventana de 1M tokens para cargar repositorios completos en el contexto y el modo `reasoning_effort: xhigh` para tareas complejas.
- Asistente de terminal con tool calling: la salida estructurada en JSON alcanza 65-72 tok/s en M3 Max, lo que lo hace adecuado para invocar herramientas del sistema en bucles agenticos con baja latencia percibida.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada sin fragmentacion.
- Atencion al cliente o chat conversacional: el pipeline `image-text-to-text` permite recibir capturas o imagenes del usuario junto con texto en conversaciones multi-turno.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y salida JSON estructurada facilita integrarlo como paso de revision o generacion automatizada en scripts de integracion.
- Investigacion sobre modelos sin censura: util para estudios de seguridad, evaluacion de sesgos y analisis de comportamiento de modelos "uncensored" en entornos controlados.
- Prototipado multimodal en local: al ejecutarse en Apple Silicon sin GPU dedicada, sirve para pruebas de concepto de aplicaciones imagen-texto en portatiles.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento disponibles son mediciones de velocidad en Apple M3 Max (GPU de 40 nucleos, 64 GB, 400 GB/s) con oMLX + DFlash-2 (`block=8`, `verify_mode="dflash"`, peticion unica):

| Carga de trabajo | Velocidad de decodificacion | Memoria MLX pico |
|---|---:|---:|
| Generacion de codigo | ~50-54 tok/s | ~22 GB |
| JSON estructurado / tool calls | ~65-72 tok/s | ~22 GB |
| Prosa general | ~45-47 tok/s | ~22 GB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: ~22 GB en inferencia con oQ4e segun las mediciones del autor; el repo ocupa 20,6 GB en disco.
- Macs recomendados: Apple Silicon con 32 GB o 64 GB o mas de memoria unificada (M1-M4). Las mediciones de referencia son de un M3 Max de 64 GB.
- Cabe en Mac de 32 GB con margen ajustado (22 GB de memoria MLX pico); 64 GB recomendado para trabajar con contexto largo.
- No esta pensado para GPU NVIDIA: el formato es MLX safetensors y la libreria es `mlx`, por lo que no se ejecuta directamente en vLLM, llama.cpp ni Ollama.
- Despliegue: oMLX (runtime MLX) con el asistente DFlash-2 (`kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit`) para decodificacion especulativa.
- Configuracion critica en `~/.omlx/model_settings.json`: `dflash_block_size: 8`, `dflash_verify_mode: "dflash"`, `dflash_draft_quant_enabled: false`. Con el valor por defecto de block size (9) y modo `adaptive`, la velocidad de decodificacion cae casi a la mitad.
- Muestreo recomendado: `temperature: 1.0`, `top_p: 0.95`, `top_k: 64`.
- Latencia y throughput: 45-72 tok/s segun carga de trabajo en M3 Max con DFlash-2; sin DFlash-2 no se reportan cifras.
- Variante de mayor fidelidad: `xjoker233/Muse-Glimmer-1.5-30B-Uncensored-oQ5e` (~19,1 GB de pesos de texto) si se prioriza calidad sobre velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e (este) | 29,6B denso | 1.048.576 | MLX oQ4e, Apple Silicon | Apache 2.0 | ~22 GB memoria, 45-72 tok/s en M3 Max con DFlash-2 |
| Muse-Glimmer-1.5-30B-Uncensored-oQ5e | 29,6B denso | 1.048.576 | MLX oQ5e, Apple Silicon | Apache 2.0 | ~19,1 GB pesos de texto, mayor fidelidad, menor velocidad |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 29,6B denso | 1.048.576 | Pesos completos (no cuantizado) | Apache 2.0 | Modelo base del que deriva esta cuantizacion |
| Muse-Glimmer-1.5-30B (Meta, original) | 29,6B denso | 1.048.576 | Pesos completos | Politica de uso de Muse-Glimmer | Version con restricciones de contenido |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo "uncensored": el ajuste del modelo base elimina o relaja las salvaguardas de contenido, por lo que puede generar respuestas inapropiadas o daninas; no es apto para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM de 30B, puede inventar hechos, APIs o referencias.
- La cuantizacion a 4 bits (aunque con capas protegidas a 6/8 bits) introduce perdida de calidad frente al modelo original; el autor ofrece la variante oQ5e para mayor fidelidad.
- Licencia Apache 2.0 sujeta a la politica de uso upstream de Muse-Glimmer; conviene revisar esa politica antes de uso comercial.
- Exclusivo para Apple Silicon con MLX: no hay pesos GGUF ni safetensors estandar para vLLM, TGI o llama.cpp.
- Requiere configuracion manual especifica de DFlash-2 en oMLX; con los valores por defecto la velocidad cae casi a la mitad.
- No se detalla la lista de idiomas soportados ni el rendimiento fuera del ingles o del dataset de calibracion.
- El recuento de parametros no esta verificado y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.
- La fecha de creacion del repo (2026-12-20) y la ausencia de benchmarks publicados limitan la evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/xjoker233/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Variante oQ5e: https://huggingface.co/xjoker233/Muse-Glimmer-1.5-30B-Uncensored-oQ5e
- Asistente DFlash-2: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Repositorio oMLX: https://github.com/jundot/omlx

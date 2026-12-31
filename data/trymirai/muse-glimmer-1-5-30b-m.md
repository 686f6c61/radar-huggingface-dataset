# trymirai/Muse-Glimmer-1.5-30B-M

## Resumen

Muse-Glimmer-1.5-30B-M es una cuantizacion de precision mixta (4 y 8 bits) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, elaborada por trymirai (Mirai Labs) y publicada el 24 de diciembre de 2026. Su proposito es reducir el peso del checkpoint original para permitir inferencia local eficiente en Apple silicon manteniendo una divergencia KL minima respecto al modelo en BF16.

El checkpoint ocupa 35,0 GB en el repositorio y combina pesos del modelo de lenguaje (15,20 GB, segun la model card) con el codificador de vision Glimmer 1.5 Vision-L en 8 bits RTN, lo que da un total de 17,19 GB. Los metadatos del Hub registran 16.693.306.496 parametros de pesos y la libreria de inferencia es `uzu`, con distribucion via Homebrew cask para macOS 27 o posterior.

Es relevante porque demostra a que la cuantizacion post-entrenamiento con destilacion de escalas puede acercarse mucho al modelo de referencia: 0,0072 KL y 97,4 % de acuerdo top-1 en la evaluacion romakl sobre 20 conversaciones. Ademas incluye un asistente de 2 bits para decodificacion especulativa derivado de DFlash2 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (son metadatos de cuantizacion; el modelo base es Muse-Glimmer-1.5-30B, detalle arquitectonico no incluido) |
| Parametros totales | 16.693.306.496 (metadatos del Hub); el nombre comercial indica 30B, discrepancia no aclarada en la informacion |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit asimetrica con escalas bfloat16, grupo 64; proyecciones K/V y 5 % de embeddings de entrada y head en INT8 simetrico, grupo 64; codificador de vision en 8-bit RTN con proyeccion de parches en BF16; asistente especulativo en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `uzu`); directorio `speculator/` con el asistente en 2 bits |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del transformer subyacente (numero de capas, dimensiones, tipo de atencion ni conmutadores MoE). Lo que si se documenta es el procedimiento de cuantizacion: 4-bit asimetrica con escalas en bfloat16 y tamano de grupo 64, con paso selectivo a INT8 simetrico (grupo 64, escalas bfloat16) para las proyecciones de clave y valor y para el 5 % de la tabla de embeddings de entrada y el head de salida. Se aplican transformadas de Hadamard aleatorias en bloques diagonales para reducir valores atipicos en activaciones y pesos.

El proceso combino cuantizacion post-entrenamiento con destilacion de las escalas de cuantizacion a partir del modelo original en BF16. La evaluacion romakl (20 conversaciones) reporta 0,0072 de divergencia KL y 97,4 % de coincidencia top-1 frente al BF16. No constan datos sobre el corpus de entrenamiento del modelo base, numero de tokens ni si se aplico RLHF o DPO.

Un elemento adicional es el asistente especulativo en 2 bits incluido en `speculator/`, derivado del DFlash2 assistant de Meta para Muse Glimmer 1.5 (licencia Apache 2.0), pensado para acelerar la decodificacion mediante propuestas especulativas.

## Capacidades

- Generacion de texto en inferencia local, con calidad medida como 97,4 % de acuerdo top-1 frente al BF16 original.
- Procesamiento de imagen: el checkpoint incluye el codificador Glimmer 1.5 Vision-L (8-bit RTN), aunque requiere un runtime compatible con la vision de Glimmer 1.5.
- Decodificacion especulativa: asistente de 2 bits incluido en el repositorio para reducir latencia por token.
- Razonamiento, codigo y matematicas: capacidad heredada del modelo base, no desglosada en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multietapa: no disponible en la informacion.
- Capacidades multilingues: no especificadas; el campo de idiomas aparece vacio en el Hub.

## Casos de uso

- Inferencia local en macOS sobre Apple silicon: el caso principal declarado. Con 15,20 GB de pesos del modelo de lenguaje (17,19 GB con vision) encaja en equipos Mac con memoria unificada de 32 GB o superior usando el CLI de Mirai instalado por Homebrew.
- Prototipado offline con vision: usar el checkpoint con el codificador Vision-L para describir imagenes o responder preguntas sobre capturas de pantalla sin enviar datos a la nube, siempre que el runtime soporte la vision de Glimmer 1.5.
- Evaluacion de cuantizacion: reproducir la metrica romakl (KL y acuerdo top-1) como referencia para comparar nuevas tecnicas de cuantizacion frente a una linea base de 0,0072 KL.
- Generacion de texto asistida por decodificacion especulativa: integrar el asistente de 2 bits de `speculator/` para reducir la latencia de generacion en entornos con memoria limitada.
- Desarrollo de runtimes: servir como checkpoint de prueba para implementar el formato `uzu` y validar la carga de pesos en cuatro y ocho bits con escalas bfloat16.
- Experimentacion de investigacion: disponer de una version compacta y con licencia Apache 2.0 del modelo de Meta para pruebas academicas sin necesidad de GPU de centro de datos.

## Benchmarks y rendimiento

| Metrica | Muse-Glimmer-1.5-30B-M | Referencia |
|---|---|---|
| Divergencia KL (romakl, 20 conversaciones) | 0.0072 | BF16 Muse-Glimmer-1.5-30B |
| Acuerdo top-1 frente a BF16 | 97.4 % | BF16 Muse-Glimmer-1.5-30B |
| Peso del modelo de lenguaje | 15.20 GB | — |
| Peso total con vision | 17.19 GB | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La evaluacion anterior mide fidelidad al BF16, no rendimiento en tareas.

## Requisitos de hardware

- El checkpoint esta orientado explicitamente a Apple silicon con macOS 27 o posterior, mediante el CLI de Mirai instalado con `brew install --cask mirai`.
- Peso de los pesos: 15,20 GB de modelo de lenguaje y 17,19 GB con el codificador de vision; el repositorio completo ocupa 35,0 GB. Para inferencia realista se recomienda memoria unificada de 32 GB o mas en Mac.
- GPUs NVIDIA/AMD: no disponible; la model card solo documenta el runtime `uzu` para Apple silicon.
- Despliegue alternativo (vLLM, llama.cpp, Ollama, TGI): no disponible; el formato `uzu` no es GGUF.
- Latencia y throughput: no disponibles de forma numerica; el asistente especulativo de 2 bits incluido indica que se contempla la aceleracion por decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-M (esta version) | 16.693.306.496 (metadatos); 30B nominales | no disponible | apache-2.0 | Hugging Face, runtime `uzu` en Apple silicon |
| meta-models/Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | apache-2.0 (enlazada desde la model card) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas versiones mas alla de la divergencia KL y el acuerdo top-1 respecto al BF16. Otros modelos comparables de la misma categoria no estan disponibles en la informacion.

## Limitaciones y advertencias

- Es una cuantizacion: introduce una divergencia de 0,0072 KL y un 3,6 % de desacuerdo top-1 frente al BF16, lo que puede notarse en tareas sensibles a la precision.
- La vision requiere un runtime que soporte Glimmer 1.5 Vision; la evaluacion KL publicada cubre solo el modelo de lenguaje, no el codificador visual.
- Existe una discrepancia entre el nombre comercial (30B), los parametros registrados en el Hub (16.693.306.496) y el peso declarado (15,20 GB); conviene verificar el tamano real antes de planificar despliegues.
- No hay informacion sobre idiomas soportados, sesgos conocidos, riesgo de alucinacion ni comportamiento de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el asistente especulativo proviene de DFlash2 de Meta bajo Apache 2.0 y el modelo base tiene su propia licencia enlazada; revisar ambas antes de distribuir derivados.
- El formato `uzu` y el CLI de Mirai limitan la portabilidad fuera de macOS y Apple silicon.
- No constan resultados de benchmarks de tareas, por lo que las capacidades reales de razonamiento, codigo y matematicas no estan verificadas con numeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Model card del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Asistente especulativo DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Licencia del asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/blob/f8417c127ef82fd30337acd210ea2a89c9f9f65c/LICENSE
- Repositorio del runtime Uzu: https://github.com/trymirai/uzu#development
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization

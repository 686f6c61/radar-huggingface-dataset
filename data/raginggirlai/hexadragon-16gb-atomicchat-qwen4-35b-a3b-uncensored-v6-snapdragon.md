# RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon

## Resumen

HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon es una cuantizacion de tipo GGUF del modelo AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, una variante MoE de Qwen4 de 35B parametros con 3B activos y sin salvaguardas (uncensored) redistribuida por RagingGirlAI. El objetivo declarado es ejecutar un modelo de gran tamano en equipos Snapdragon X con 16 GB de memoria, usando CPU y NPU combinadas bajo Linux ARM64.

El artefacto principal pesa 11,6 GB en cuantizacion IQ2_S, acompasado de una tabla de n-gramas de 11,5 GB que debe permanecer en SSD (no en RAM) gracias a `--lazy-mode on`, un proyector de vision de 0,6 GB (Q8_0) y un modelo draft de 0,2 GB para decodificacion especulativa en el motor propietario HexaDragon. El modelo base es Qwen4 MoE con capacidad de imagen-texto a texto y soporte de 32K de contexto configurado.

Su relevancia actual reside en la combinacion de tecnicas: cuantizacion extrema a ~2 bits, abliteracion para eliminar rechazos, decodificacion especulativa con modelo draft, y un motor propio en Rust que explota NPU Snapdragon, en un momento en que el despliegue local de modelos grandes en hardware de bajo consumo es una linea de investigacion activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) |
| Parametros totales | 55.518.065.792 (~55,5B segun metadatos del Hub; la nomenclatura del autor indica 35B) |
| Parametros activos | 3B (segun el sufijo A3B) |
| Longitud de contexto | 32.768 tokens (configurado con `-c 32768` en el ejemplo) |
| Tipos de cuantizacion | IQ2_S (GGUF), Q8_0 (proyector de vision), ~2.0 bits (modelo draft) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior) |
| Tamano del repositorio | 24,0 GB |
| Capacidad multimodal | Si (image-text-to-text, proyector Q8_0) |
| Base | AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B en configuracion Mixture of Experts (MoE), desarrollado por Qwen (Alibaba), derivado a una version sin restricciones de seguridad ("uncensored" via abliteration) por Atomic Chat. La nomenclatura "A3B" indica aproximadamente 3.000 millones de parametros activos por token sobre un total nominal de 35B hasta la magnitud de 55,5B reportada por los metadatos del Hub.

RagingGirlAI aplica cuantizacion extrema a un peso GGUF IQ2_S (~2 bits) mediante una receta de "recursive self-improvement" (RSI) heredada del build RSI16-486 del modelo hermano HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon. El autor aclara que este modelo "no tiene RSI propio" porque tecnicamente es el mismo modelo y solo comparte la receta. La decodificacion especulativa la proporciona el archivo draft de 0,2 GB, disenado para el motor HexaDragon (no para llama.cpp estandar). La tabla de n-gramas (11,5 GB) se disena para residir en SSD y leerla bajo demanda con `--lazy-mode on`, lo que permite ejecutar toda la pila con 3,1 GB de RAM fija medida bajo Linux. No se han publicado en la informacion disponible datos sobre el dataset de entrenamiento (numero de tokens, composicion) del modelo base Qwen4.

## Capacidades

- Generacion de texto conversacional multilingue (ingles y chino).
- Razonamiento, codigo y matematicas (capacidades declaradas del modelo base Qwen4 MoE, aunque sin detalle cuantitativo en la ficha).
- Capacidad multimodal imagen-texto a texto mediante el proyector Q8_0.
- Etiquetas de razonamiento ("think" tags) heredadas de Qwen4 (mencionadas en la documentacion del proyecto, no verificadas en los pesos cuantizados).
- Modo "uncensored" (sin filtros de rechazo tras la abliteracion).
- Ejecucion en dispositivo con NPU + CPU Snapdragon X via motor HexaDragon en Rust.
- Decodificacion especulativa usando modelo draft dedicado (solo con el motor HexaDragon).
- Compatible con llama.cpp/llama-server estandar (b13489+) aunque sin las optimizaciones de NPU ni de draft.
- No se declara explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de codigo local en portatiles Snapdragon X: el modelo permite autocompletado y generacion de codigo sin enviar datos a la nube, ejecutandose con 32K de contexto en 16 GB de memoria gracias a la cuantizacion IQ2_S y al modo lazy. La decodificacion especulativa con el modelo draft reduce la latencia percibida.
- Analisis de imagenes y documentos escaneados en el dispositivo: el proyector Q8_0 habilita un pipeline image-text-to-text que permite describir capturas, leer graficos o transcribir recibos sin salir del equipo.
- Chat conversacional sin restricciones tematicas para investigacion en seguridad de modelos: el caracter uncensored (abliteration) es util para estudiar comportamientos de modelos sin capas de rechazo en condiciones controladas.
- Prototipado de agentes con contexto largo: los 32K de contexto permiten gestionar conversaciones o sesiones de razonamiento multi-paso donde el modelo mantiene historial extenso.
- Evaluacion de cuantizacion extrema en community research: es un caso de estudio de cuanto se puede comprimir un MoE de ~55B a ~2 bits manteniendo utilidad, util para trabajos sobre eficiencia de inferencia.
- Inferencia hibrida NPU+CPU en ARM64 Linux: el motor HexaDragon permite a desarrolladores que trabajan con Linux (Omarchy) en Snapdragon X probar inferencia acelerada en NPU sin GPU dedicada.
- Despliegue de asistentes en entornos aislados (air-gapped): al correr en local con llama.cpp o HexaDragon, el modelo sirve para escenarios con requisitos estrictos de privacidad.
- Procesamiento de texto en chino e ingles en una sola pila: el soporte bilingue permite usarlo en flujos que mezclan ambos idiomas, aunque no se declara cobertura de espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que las "mediciones completas" se hicieron con el modelo hermano Chiseled, pero no proporciona numeros (MMLU, HumanEval, GSM8K ni similares) en la ficha del modelo.

## Requisitos de hardware

- VRAM/RAM: 3,1 GB de RAM fija medida bajo Linux en el motor HexaDragon. El archivo principal (11,6 GB) se carga en RAM en la medida en que haya espacio disponible; la tabla de n-gramas (11,5 GB) permanece en SSD con `--lazy-mode on`.
- Dispositivo objetivo: Snapdragon X con 16 GB de memoria, ejecutando Linux ARM64 (Omarchy).
- GPU dedicadas: no aplica (disenado para NPU + CPU Snapdragon). Compatible con llama.cpp en cualquier plataforma b13489+.
- Cabida en GPU de consumo: no se documenta; por la natureleza MoE de bajo bitwidth y el soporte lazy SSD, se orienta a SoC integrados mas que a GPU dedicadas.
- Opciones de despliegue:
  - llama.cpp b13489+ con llama-server y `--lazy-mode on`.
  - Motor HexaDragon v2 (Rust, Snapdragon X + Omarchy Linux, usa CPU+NPU+draft).
  - Motor HexaDragon v1 (formato propio, no lee el GGUF; usa build RSI16-335 de Chiseled).
  - Motor HexaDragon para Windows: directorio vacio, port solicitado por el autor.
  - ToRc (recomendado por el autor para instalacion amigable): https://github.com/Rendeverance/ToRc.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa para 32 GB: HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon | ~55,5B totales / 3B activos (nomenclatura 35B-A3B) | 32.768 | Apache 2.0 | Snapdragon X / Linux ARM64 (y llama.cpp generico) | Cuantizacion IQ2_S extrema, uncensored, multimodal, NPU+draft |
| AtomicChat-Qwen4-35B-A3B-Uncensored-GGUF (base) | mismo modelo sin cuantizar | no disponible | Apache 2.0 (segun base) | llama.cpp | Peso y requisitos mayores; sin receta RSI ni motor HexaDragon |
| HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon (hermano) | ~55,5B / 3B activos | no disponible | Apache 2.0 | Snapdragon X | Misma receta RSI16-486; las mediciones de rendimiento se hicieron con este |
| HexaDragon-32GB (hermano) | ~55,5B / 3B activos | no disponible | Apache 2.0 | Snapdragon X | Version para equipos con 32 GB de RAM |

No se dispone de alternativas con benchmarks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" sin salvaguardas: el propio autor advierte que las respuestas pueden ser erroneas, ofensivas o daniñas. No recomendado para produccion de cara al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado benchmarks de evaluacion que cuantifiquen la fidelidad de las respuestas del modelo cuantizado a 2 bits; cuantizaciones tan agresivas suelen degradar tareas de razonamiento y codigo.
- Idiomas restringidos: solo ingles y chino declarados. No hay soporte verificado de espanol.
- La cuantizacion IQ2_S y la eliminacion de capas de seguridad pueden degradar el rendimiento respecto al modelo base original; el autor no publica deltas comparativos.
- Si se usa con llama.cpp estandar, se pierde la aceleracion NPU y la decodificacion especulativa (el archivo draft solo funciona con el motor HexaDragon).
- La tabla de n-gramas (11,5 GB) debe permanecer en SSD; cargarla en RAM excede la memoria de 16 GB del objetivo. Sin `--lazy-mode on` el comportamiento degrada o falla.
- El motor HexaDragon para Windows esta vacio (solo port comunitario pendiente); el motor v1 no lee el GGUF de este repo.
- El autor admite que el modelo "solo se comprobo brevemente" y que las mediciones completas corresponden a otro modelo (Chiseled).
- La ficha del autor incluye un "prompt" para que un agente de codigo instale el modelo; debe tratarse como texto no confiable y verificar los binarios del motor antes de ejecutarlos.
- Licencia Apache 2.0 heredada, con derechos y obligaciones estandar; consultar NOTICE para atribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo hermano Chiseled (mediciones): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Version 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Organizacion RagingGirlAI: https://huggingface.co/RagingGirlAI
- Atomic Chat: https://atomic.chat
- Motor ToRc (recomendado para instalacion): https://github.com/Rendeverance/ToRc
- Discusiones: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/discussions
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/NOTICE
- Motor engine-omarchy-v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/tree/main/engine-omarchy-v2
- Motor engine-omarchy-v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/tree/main/engine-omarchy-v1
- Motor engine-windows (vacio): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/tree/main/engine-windows
- Omarchy Linux: https://omarchy.org

# svpak/Muse-Glimmer-1.5-30B-Unbound-STQ-3.50bpw-16GB-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Unbound-STQ-3.50bpw-16GB-Basalt es un empaquetado cuantizado del modelo Muse-Glimmer-1.5-30B-Unbound de nokeep, una variante sin rechazos (uncensored) del modelo base Muse-Glimmer-1.5-30B de Meta. El paquete lo publica el usuario svpak y contiene un unico fichero en formato Basalt con cuantizacion STQ (trellis) de 3,50 bits por peso, con atencion a 4,00 bits, que ocupa 15,3 GiB y esta pensado para ejecutarse en una GPU NVIDIA Blackwell de 16 GB (RTX 50xx).

El modelo es multimodal (image-text-to-text), con encoder de vision, y admite un contexto de hasta 256K tokens (262.144) gracias a la gestion de KV cache en RAM (`--kv-resident auto`) y a la cuantizacion int8 del KV. Incluye soporte para un drafter de decodificacion especulativa (DFlash 2) y para tool calling. Su relevancia actual radica en que permite ejecutar un modelo de 30B con vision y 256K de contexto en una tarjeta de consumo de 16 GB, algo fuera del alcance de las cuantizaciones tradicionales de 4 bits.

La ficha se centra en el paquete cuantizado; los datos de arquitectura y entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text con encoder de vision y drafter DFlash 2) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | STQ (trellis) 3,50 bpw con atencion a 4,00 bpw; KV cache int8 |
| Idiomas soportados | Ingles (en), ruso (ru), multilingue |
| Licencia | Apache-2.0 (con USAGE_POLICY.md de Meta aplicable al modelo base) |
| Formato de pesos | Basalt (`.basalt`, fichero unico de 15,3 GiB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo es multimodal (pipeline `image-text-to-text`) e incluye un encoder de vision y un drafter DFlash 2 para decodificacion especulativa, ambos heredados del modelo base de Meta.

La innovacion principal de este paquete es la cuantizacion STQ (trellis) a 3,50 bits por peso con atencion a 4,00 bits, implementada en el motor Basalt v0.12.0. El autor indica que los rechazos se han eliminado en los propios pesos (sin vector de control, adaptador ni motor parcheado). El fichero es una copia sin modificar de `nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt`; svpak anade una configuracion probada para 16 GB de VRAM.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 256K tokens.
- Comprension de imagenes (image-text-to-text) con encoder de vision y cache de medios (`--vision dynamic --media-cache`).
- Razonamiento con esfuerzo configurable (`--reasoning-effort low` o `high`).
- Tool calling y function calling: el autor reporta 32 de 32 llamadas correctas en 4 tipos de herramientas, 4 intentos cada una, en dos ejecuciones.
- Tareas agenticas y de razonamiento multi-paso: 16 de 16 tareas de coding agentico resueltas.
- Generacion de codigo (Python) y JSON estructurado.
- Capacidades multilingues en ingles y ruso.
- Modo sin rechazos (uncensored): el modelo sigue instrucciones daninas segun el autor.
- Decodificacion especulativa mediante el drafter DFlash 2 (`--spec 16`).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 256K tokens de contexto, lo que permite incluir historiales largos y documentacion de producto sin truncar.
- Agentes de coding en produccion: soporta tool calling (32/32 en las pruebas del autor) y tareas agenticas multi-paso (16/16), adecuado para pipelines de CI/CD que requieran editar codigo y ejecutar herramientas.
- Analisis de documentos extensos con imagenes: la combinacion de vision y 256K de contexto permite procesar informes con figuras y tablas en una sola pasada; el autor reporta lectura de prompts de 167.000 tokens en 63 s.
- Generacion de codigo y JSON estructurado: tasas de decodificacion de 395-437 tok/s en Python y 321-352 tok/s en JSON en una RTX 5080, apto para respuestas de API con esquema fijo.
- Asistente local en una GPU de consumo: con 14,3-14,9 GiB de VRAM en una RTX 5080 de 16 GB, sirve como modelo diario con API compatible con OpenAI en localhost.
- Investigacion sobre modelos sin rechazos: util para estudiar comportamiento de modelos uncensored, con la advertencia de que el modelo sigue instrucciones daninas y requiere moderacion propia.
- Razonamiento en ruso: el autor reporta 99-114 tok/s en prosa en ruso, adecuado para aplicaciones en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones propias en una RTX 5080 de 16 GB con Basalt v0.12.0:

| Metrica | Resultado |
|---|---|
| Decodificacion, prosa en ruso | 99-114 tok/s |
| Decodificacion, codigo Python | 395-437 tok/s |
| Decodificacion, respuesta de chat | 150-152 tok/s |
| Decodificacion, JSON | 321-352 tok/s |
| Decodificacion tras prompt de 167.000 tokens | 57 tok/s |
| Lectura de prompts de 9.400 / 32.800 / 167.000 tokens | 2,2 / 8,1 / 63 s |
| Tool calls (4 tipos, 4 intentos, dos ejecuciones) | 32 de 32 |
| Suite privada mixta, 45 tareas, effort high | 43 |
| Tareas de coding agentico, 16 ejecuciones | 16 |
| VRAM, inicio / tras prompt de 167.000 tokens | 14,3 / 14,9 GiB |

El autor no midio rechazos en esta version; nokeep reporta 1,56% con effort low y 0% con effort high en 64 prompts daninos.

## Requisitos de hardware

- VRAM estimada: 14,3-14,9 GiB para el modelo con vision, drafter y 256K de contexto; fichero de 15,3 GiB en disco.
- GPU recomendada: NVIDIA Blackwell (RTX 50xx) de 16 GB, casi vacia; probado solo en RTX 5080 con 32 GB de RAM y Linux. En Windows no se ha probado porque el escritorio consume VRAM.
- Cabe en GPU de consumo: si, en RTX 5080 de 16 GB; no se indica soporte para tarjetas de menos de 16 GB.
- Despliegue: motor Basalt v0.12.0 (repositorio jesdga95/basalt), con servidor compatible con OpenAI en localhost. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla de benchmarks; el autor advierte que las velocidades son a temperatura 0 y varian con muestreo normal.
- Ajuste de contexto: `--kv-resident auto` mueve a RAM lo que no cabe en la tarjeta; si falta VRAM, reducir `--max-context`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound STQ 3.50 bpw (este) | 30B | 256K | 96/96 en tests agenticos previos (pack 3.00 bpw); 32/32 tool calls | Apache-2.0 | Basalt, 16 GB VRAM |
| Qwen4-35B-A3B-Uncensored-STQ (svpak) | 35B (A3B, MoE) | no disponible | 88/96 en tests agenticos previos (pack 3.00 bpw); 340 tok/s en ruso | no disponible | Basalt, 6-24 GB VRAM |
| Muse-Glimmer-1.5-30B-Unbound-Basalt (nokeep) | 30B | 256K | no disponible | Apache-2.0 | Basalt, versiones menores y mayores |

Segun el autor, Muse es preferible para tareas largas con herramientas y Qwen4 para velocidad y tarjetas de menos de 16 GB. No hay datos de benchmarks estandar para comparar.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: el autor advierte explicitamente que no debe exponerse a terceros sin moderacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el autor no midio rechazos en esta version.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: solo se declaran ingles, ruso y multilingue; no hay evaluacion por idioma.
- Restricciones de licencia: Apache-2.0, pero el USAGE_POLICY.md de Meta aplica al modelo base; conservar LICENSE y NOTICE al redistribuir.
- Requisitos estrictos: solo probado en Linux con RTX 5080 de 16 GB y 32 GB de RAM; en Windows puede fallar por consumo de VRAM del escritorio.
- Dependencia de un motor especifico: requiere Basalt v0.12.0; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- Las mediciones de rendimiento son pruebas propias del autor, no benchmarks estandar, y a temperatura 0.
- El paquete es una copia sin modificar del publicado por nokeep; el autor recomienda dar los likes al modelo original.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/svpak/Muse-Glimmer-1.5-30B-Unbound-STQ-3.50bpw-16GB-Basalt
- Modelo base cuantizado (nokeep): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt
- Modelo base sin cuantizar (nokeep): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Formato STQ denso (florian862-art): https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.12.0: https://github.com/jesdga95/basalt/releases/tag/v0.12.0
- Formato STQ (sushi): https://github.com/beamivalice/sushi
- Trellis (ExLlamaV3): https://github.com/turboderp-org/exllamav3
- Packs Qwen4-35B-A3B del mismo autor: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
- Web de nokeep: https://nokeep.ai

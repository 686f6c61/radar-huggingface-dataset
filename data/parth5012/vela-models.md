# parth5012/vela-models

## Resumen

Vela-models es un repositorio espejo (mirror) consolidado e inmutable que agrupa modelos pre-cuantizados para inferencia on-device, orientados al runtime Vela sobre Android. Lo publica el usuario parth5012 y no contiene un modelo propio entrenado por el autor, sino un catálogo de pesos de terceros verificados y empaquetados con checksums. El repositorio incluye un catálogo legible por máquina (manifest.json) y un fichero SHA256SUMS para validación de integridad.

El catálogo documentado contiene dos entradas: Needle-3 en variante de 20 capas con formato `cact` (licencia Apache-2.0) y SmolLM 135M Instruct en cuantización Q4_K_M con formato GGUF (licencia Apache-2.0). El dato de parámetros totales reportado por safetensors (134.515.008) coincide con el orden de magnitud de SmolLM 135M, lo que sugiere que el recuento corresponde a ese checkpoint y no al conjunto del repositorio.

La relevancia actual del repositorio es operativa: facilita el despliegue reproducible de modelos pequeños en dispositivos móviles Android mediante cuantización de 4 bits, con licencias permisivas y verificación criptográfica de los binarios. No obstante, el proyecto tiene cero descargas y cero likes en el momento de la consulta, y la licencia agregada del repositorio se declara como mixta (OSI y Llama 3.2), lo que exige revisión caso por caso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de catálogo: Needle-3 y SmolLM 135M; arquitecturas no detalladas en la información) |
| Parámetros totales | 134.515.008 (dato de safetensors, presumiblemente SmolLM 135M) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (SmolLM 135M); `cact` sin cuantización declarada (Needle-3) |
| Idiomas soportados | no disponible |
| Licencia | mixta: Apache-2.0 (entradas del catálogo) y Llama 3.2 (licencia agregada del repo) |
| Formato de pesos | GGUF y `cact` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de los modelos del catálogo más allá de su identificador. Needle-3 se distribuye en una variante de 20 capas en formato `cact`, un contenedor propietario del runtime Cactus orientado a ejecución on-device. SmolLM 135M Instruct es un modelo de lenguaje pequeño de Hugging Face distribuido en GGUF con cuantización Q4_K_M, pensado para inferencia con memoria reducida.

El repositorio no documenta datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO) para ninguna de las entradas. Tampoco se describen innovaciones técnicas propias: el valor del proyecto reside en la consolidación, el versionado inmutable y la verificación de integridad de pesos ya existentes, no en el desarrollo de nuevos modelos.

## Capacidades

- Generación de texto conversacional: SmolLM 135M Instruct está etiquetado como modelo instructivo y el repositorio declara la tarea `conversational`.
- Ejecución on-device: los formatos GGUF y `cact` están pensados para inferencia local en Android con el runtime Vela/Cactus.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que los artefactos pueden servirse a través de infraestructura de endpoints compatible.
- Verificación de integridad: catálogo `manifest.json` y checksums `SHA256SUMS` para validar los binarios descargados.
- Capacidades de razonamiento, código, matemáticas, visión, audio, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones Android: SmolLM 135M en Q4_K_M ocupa un espacio reducido y puede ejecutarse en el dispositivo sin conexión, lo que permite respuestas con baja latencia y sin enviar datos del usuario a un servidor.
- Prototipado de funciones de texto en móvil: el formato GGUF y el runtime Vela permiten integrar generación de texto en una app de demostración antes de decidir si se escala a un modelo mayor.
- Despliegue reproducible en pipelines de CI: los checksums SHA256SUMS permiten validar que los pesos descargados no han sido alterados, lo que encaja en flujos de build que requieren artefactos verificados.
- Aplicaciones de privacidad estricta: al ejecutarse localmente, el modelo evita el tránsito de prompts por red, adecuado para borradores de texto o clasificación sencilla en entornos regulados.
- Pruebas de integración del runtime Cactus/Vela: Needle-3 en formato `cact` sirve como artefacto de referencia para validar el cargador y el motor de inferencia del runtime.
- Distribución de modelos en entornos con ancho de banda limitado: el tamaño del repositorio (0,1 GB) y la cuantización Q4_K_M facilitan la descarga y el almacenamiento en dispositivos con poca capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del checkpoint (134,5 M de parámetros) y la cuantización Q4_K_M, la huella de pesos ronda unas decenas de MB, aunque no se confirma en la información.
- GPU recomendadas: no disponible; el objetivo declarado es ejecución on-device en Android, no servidores con GPU dedicada.
- Cabe en GPU de consumo: probablemente sí para SmolLM 135M Q4_K_M por su tamaño reducido, aunque no se aportan requisitos oficiales.
- Opciones de despliegue: runtime Vela/Cactus (formato `cact`), llama.cpp u otros cargadores GGUF para el checkpoint Q4_K_M; la etiqueta `endpoints_compatible` sugiere servicio vía endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vela-models (SmolLM 135M Q4_K_M) | 134,5 M | no disponible | GGUF | Apache-2.0 | Repositorio público, 0 descargas |
| SmolLM 135M Instruct (original) | 135 M | no disponible en esta ficha | safetensors/GGUF | Apache-2.0 | Hugging Face, ampliamente distribuido |
| Needle-3 20-layer (entrada del catálogo) | no disponible | no disponible | `cact` | Apache-2.0 | Incluido en el repositorio |
| Modelos on-device comparables (p. ej. Qwen2.5-0.5B Instruct) | ~500 M | no disponible en esta ficha | GGUF/safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita a datos de catálogo; no hay métricas de rendimiento publicadas que permitan contrastar calidad entre estas opciones.

## Limitaciones y advertencias

- El repositorio es un espejo de pesos de terceros, no un modelo propio: la responsabilidad sobre sesgos y calidad recae en los modelos originales (SmolLM 135M y Needle-3).
- Licencia mixta (OSI y Llama 3.2): aunque las entradas del catálogo se declaran Apache-2.0, la licencia agregada del repositorio incluye términos de Llama 3.2, por lo que el uso comercial requiere revisión legal específica.
- Riesgo de alucinación: un modelo de 135 M de parámetros tiene capacidad limitada de razonamiento y factualidad; no es adecuado para tareas que exijan precisión alta sin verificación.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingüe o conversaciones largas.
- Madurez del proyecto: cero descargas y cero likes en el momento de la consulta; sin historial de uso que respalde su fiabilidad en producción.
- Formatos propietarios: el contenedor `cact` requiere el runtime Cactus/Vela, lo que limita la portabilidad a otros motores de inferencia.
- Ausencia de benchmarks: no hay datos publicados que permitan estimar calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/parth5012/vela-models
- Catálogo del repositorio: https://huggingface.co/parth5012/vela-models/blob/main/manifest.json
- Checksums: https://huggingface.co/parth5012/vela-models/blob/main/SHA256SUMS
- Directorio Needle-3 (20-layer, `cact`): https://huggingface.co/parth5012/vela-models/tree/main/models/needle3-20layer-cact
- Directorio SmolLM 135M Instruct Q4_K_M: https://huggingface.co/parth5012/vela-models/tree/main/models/smollm-135m-instruct-q4km

# rifkiadiyat/Xiaomi-OCR-0-mmproj-GGUF

## Resumen

Xiaomi-OCR-0-mmproj-GGUF es un repositorio de proyectores de visión (mmproj) en formato GGUF para el modelo Xiaomi-OCR-0, un modelo multimodal de tipo image-text-to-text especializado en OCR de recibos y documentos. Lo publica el usuario rifkiadiyat, no afiliado a Xiaomi ni a prithivMLmods, y su función es exclusivamente servir de puente visual para llama.cpp: no es un modelo autónomo, sino el componente que traduce imágenes a embeddings que consume el modelo de lenguaje.

El modelo base, xiaomi-research/Xiaomi-OCR-0, cuenta con 100.592.896 parámetros en sus pesos safetensors y está orientado a la extracción de texto estructurado a partir de imágenes de recibos y documentos escaneados. Este repositorio aporta cuatro variantes del proyector (F16, Q8_0, Q6_K y Q4_K_M) con checksums verificables, pensadas para reducir el peso del componente visual en despliegues locales.

La relevancia actual del artefacto es práctica: permite ejecutar un pipeline OCR multimodal completo en llama.cpp combinando el fichero de lenguaje `Xiaomi-OCR-0.Q6_K.gguf` de prithivMLmods con uno de estos proyectores mediante los parámetros `-m` y `--mmproj`. El autor documenta mediciones de latencia y precisión sobre 14 recibos públicos en un emulador Android, lo que da una referencia útil aunque limitada para despliegues en dispositivos móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de visión (mmproj) para modelo multimodal image-text-to-text; arquitectura interna del modelo base no disponible |
| Parametros totales | 100.592.896 (modelo base, safetensors); tamaño de los proyectores entre 77 MB y 205 MB según cuantización |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M (solo del proyector) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mmproj) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente el proyector de visión, el componente que alinea representaciones visuales con el espacio de embeddings del modelo de lenguaje. No se dispone de información sobre la arquitectura interna del modelo base Xiaomi-OCR-0 (tipo de encoder visual, número de capas, mecanismo de fusión multimodal ni longitud de contexto). El modelo base está etiquetado como image-text-to-text y especializado en OCR de recibos.

Los ficheros se generaron con las herramientas de llama.cpp. El F16 se convirtió desde xiaomi-research/Xiaomi-OCR-0 con `convert_hf_to_gguf.py` usando `--mmproj --outtype f16`; las variantes Q8_0, Q6_K y Q4_K_M se cuantizaron desde el proyector BF16 de prithivMLmods/Xiaomi-OCR-0-GGUF con `llama-quantize` (commit `1b6935b`), aplicando la receta por defecto de cada tipo. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Extracción de texto a partir de imágenes de recibos y documentos (OCR estructurado).
- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Integración con llama.cpp mediante el par `-m` (modelo de lenguaje) y `--mmproj` (este proyector).
- Cuatro niveles de cuantización del proyector para ajustar tamaño y precisión.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de tickets y recibos: el pipeline completo (modelo de lenguaje Q6_K más proyector) extrae campos como comercio, fecha e importe de imágenes de recibos, tal como se evaluó sobre 14 recibos de CORD v2 y AraReceipt.
- Automatización contable en local: al ejecutarse en llama.cpp sin dependencia de servicios en la nube, permite procesar lotes de facturas o tickets en equipos propios manteniendo los datos en el dispositivo.
- Despliegue en dispositivos móviles o embebidos: las variantes Q4_K_M (77 MB) y Q6_K (92 MB) reducen el peso del componente visual para entornos con memoria limitada, aunque el autor solo midió en emulador Android, no en teléfonos reales.
- Aplicaciones de gastos y reembolsos: extracción de fecha e importe para prellenar formularios, con la salvedad de que la precisión medida en el campo de comercio fue baja (0 de 6 aciertos).
- Prototipado rápido de pipelines OCR multimodales: sirve como referencia para validar la integración mmproj en llama.cpp antes de invertir en infraestructura mayor.
- Archivado documental con verificación de integridad: los checksums SHA-256 publicados permiten validar cada fichero en pipelines de CI o distribución de artefactos.

## Benchmarks y rendimiento

El autor publica mediciones sobre 14 recibos públicos (8 de CORD v2, 6 de AraReceipt) en un emulador Android, usando el modelo de lenguaje Q6_K y la misma build de llama.cpp para todas las filas. Cada variante se ejecutó dos veces.

| Variante | Mediana (s) | Aciertos totales | Comercio | Fecha | Cambios respecto a BF16 |
|---|---|---|---|---|---|
| BF16 (upstream) | ~48 | 12/14 | 0/6 | 6/6 | — |
| F16 | 9,8 y 8,9 | 12/14 | no disponible | no disponible | Ninguno |
| Q8_0 | 9,8 y 9,1 | 13/14 | no disponible | no disponible | 1 recibo de incorrecto a correcto; otro sigue incorrecto con salida distinta |
| Q6_K | 11,6 y 10,9 | 12/14 | no disponible | no disponible | Ninguno |
| Q4_K_M | 10,9 y 10,3 | 12/14 | no disponible | no disponible | 1 de incorrecto a correcto; otro de correcto a incorrecto |

El propio autor advierte que 14 recibos son insuficientes para detectar diferencias pequeñas de precisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el proyector ocupa entre 77 MB (Q4_K_M) y 205 MB (F16); a ello se suma el modelo de lenguaje Q6_K, cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: no disponibles; el autor solo probó en emulador Android, no en GPU de escritorio ni en teléfonos.
- Cabe en GPU de consumo: previsiblemente sí para el proyector en cualquier GPU moderna, pero no hay mediciones que lo confirmen.
- Opciones de despliegue: llama.cpp con soporte multimodal (`-m` para el modelo de lenguaje y `--mmproj` para este fichero).
- Latencia: medianas de 8,9 a 11,6 s por recibo en emulador Android con la variante cuantizada; BF16 tardó unos 48 s. No hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 (este artefacto, proyector GGUF) | 100,6 M (base) | no disponible | OCR de recibos | Apache-2.0 | GGUF en HF |
| prithivMLmods/Xiaomi-OCR-0-GGUF | mismo modelo base | no disponible | OCR de recibos, cuantizaciones del LM | Apache-2.0 | GGUF en HF |
| xiaomi-research/Xiaomi-OCR-0 | 100,6 M | no disponible | OCR de recibos, pesos originales | Apache-2.0 | Safetensors en HF |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el fichero de lenguaje `Xiaomi-OCR-0.Q6_K.gguf` de prithivMLmods (revisión y sha256 especificados) para funcionar.
- Precisión baja en el campo de comercio: 0 de 6 aciertos en la prueba del autor con BF16.
- Evaluación muy limitada: solo 14 recibos, insuficiente para conclusiones sobre diferencias de precisión entre cuantizaciones.
- No probado en teléfonos reales, solo en emulador Android.
- No probado con otras cuantizaciones del modelo de lenguaje distintas de Q6_K.
- Riesgo de alucinación y de campos mal extraídos inherente a los modelos OCR generativos; no cuantificado en la documentación.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; conviene validar el rendimiento en el idioma objetivo antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero el autor no está afiliado a Xiaomi ni a prithivMLmods; verificar la procedencia y los checksums antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rifkiadiyat/Xiaomi-OCR-0-mmproj-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Cuantizaciones del modelo de lenguaje: https://huggingface.co/prithivMLmods/Xiaomi-OCR-0-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp (herramientas de conversión y cuantización): no disponible en la información proporcionada

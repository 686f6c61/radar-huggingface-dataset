# PaulZaff/sam_onnx

## Resumen

`PaulZaff/sam_onnx` es un repositorio de artefactos ONNX que contiene una exportación del modelo SAM 2.1 Hiera tiny de Meta, segmentación de imagen y vídeo basada en prompts. El paquete se compone de dos grafos: `encoder.onnx` (109 473 919 bytes) y `decoder.onnx` (20 655 795 bytes), en opset 17, con licencia Apache-2.0 y un tamaño total de repositorio de aproximadamente 0,1 GB.

El propósito declarado en la model card es servir como submódulo (`Models/SAM/sam2.1-hiera-tiny`) de un repositorio principal mayor, donde el par ONNX se emplea para la propagación entre fotogramas o cortes. La conversión procede de `cstr/sam2.1-hiera-tiny-ONNX` y no incluye los pesos `.pth` originales.

Su relevancia es acotada: no es un modelo de lenguaje ni una publicación de investigación nueva, sino un espejo de pesos ya convertidos, con hashes SHA-256 documentados en `MANIFEST.json` para tareas de auditoría y verificación de integridad. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Hiera tiny (segmentación de imagen y vídeo, encoder + decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; exportación en ONNX opset 17 sin cuantización declarada |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `decoder.onnx`) |
| Tamano del repositorio | ~0,1 GB |
| Opset ONNX | 17 |
| Origen de la conversion | `cstr/sam2.1-hiera-tiny-ONNX` |
| Libreria declarada | onnx |

## Arquitectura y entrenamiento

El modelo subyacente es SAM 2.1 en su variante Hiera tiny, un sistema de segmentación de imagen y vídeo que responde a prompts (puntos, cajas o máscaras) y que en SAM 2 incorpora memoria para propagar máscaras a lo largo de secuencias de vídeo. La exportación divide la inferencia en dos grafos: un encoder de imagen que produce representaciones y un decoder que, a partir de esas representaciones y de los prompts, genera las máscaras.

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni sobre etapas de ajuste como RLHF o DPO. La model card no documenta innovaciones técnicas adicionales más allá del proceso de conversión a ONNX, que se limita a fijar opset 17 y a separar encoder y decoder en dos ficheros con hashes registrados en `MANIFEST.json`.

## Capacidades

- Segmentación de imagen y vídeo guiada por prompts (puntos, cajas, máscaras), heredada de SAM 2.1.
- Propagación de máscaras entre fotogramas o cortes, que es el uso declarado en el repositorio principal del autor.
- Ejecución mediante runtime ONNX, sin dependencia de los pesos `.pth` originales.
- Verificación de integridad mediante SHA-256 documentado en `MANIFEST.json`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Propagación de máscaras en vídeo o en pilas de imágenes: el par encoder/decoder permite segmentar un objeto en un corte inicial y propagar la máscara a los cortes siguientes, que es exactamente el escenario descrito en la model card.
- Segmentación interactiva en herramientas de anotación: el decoder acepta prompts del usuario y devuelve máscaras, lo que encaja en flujos de etiquetado asistido donde el anotador corrige con clics.
- Integración en aplicaciones de escritorio o servidor con runtime ONNX: al no requerir PyTorch ni los pesos `.pth`, el despliegue se simplifica en entornos con ONNX Runtime.
- Preprocesado de pipelines de visión por computador: generar máscaras de objetos para tareas posteriores de recorte, medición o conteo.
- Auditoría y distribución de artefactos: el `MANIFEST.json` con SHA-256 y origen de cada grafo permite verificar que los pesos desplegados son los esperados.
- Uso como submódulo en un repositorio mayor: `git submodule update --init Models/SAM/sam2.1-hiera-tiny` recupera los grafos en la ruta esperada por el proyecto principal.
- Prototipado de segmentación con requisitos de huella reducida: el conjunto completo ocupa unos 0,1 GB, adecuado para entornos con espacio limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de segmentación (J&F, mIoU u otras) ni comparativas con otras variantes de SAM 2.1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los grafos suman unos 130 MB en disco, por lo que la huella en memoria es reducida, pero no se documenta el pico de activaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el tamaño de los ficheros sugiere que es viable en GPU de gama media, pero es una inferencia no documentada.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `PaulZaff/sam_onnx` (SAM 2.1 Hiera tiny, ONNX) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| `cstr/sam2.1-hiera-tiny-ONNX` | no disponible | no aplica | no disponible | no disponible | Hugging Face (origen de la conversión) |
| SAM 2.1 Hiera tiny original (Meta) | no disponible | no aplica | no disponible | Apache-2.0 (según la model card) | Pesos `.pth` originales, no incluidos aquí |

La comparativa se limita a variantes del mismo modelo; no se dispone de datos de benchmarks ni de parámetros para contrastar con alternativas de segmentación como SAM 2.1 Hiera small/base/large.

## Limitaciones y advertencias

- El repositorio es un espejo de artefactos ONNX, no una publicación de investigación: no aporta mejoras sobre SAM 2.1 Hiera tiny.
- No se documentan sesgos del modelo; al ser un modelo de segmentación, los sesgos heredados de los datos de entrenamiento de SAM 2.1 no están analizados aquí.
- Riesgo de alucinación en el sentido de máscaras incorrectas o incompletas: no hay métricas publicadas que cuantifiquen la precisión.
- No se declaran idiomas soportados ni pipeline en los metadatos de Hugging Face.
- La licencia Apache-2.0 se indica para código y pesos, con el texto en `LICENSE`; conviene revisar ese fichero antes de un uso comercial.
- El `MANIFEST.json` no se lee en tiempo de ejecución: solo sirve para scripts de conferencia y auditoría.
- El repositorio registra 0 descargas y 0 likes, y no hay evidencia de mantenimiento posterior a la creación (18 de diciembre de 2026).
- La model card está redactada en portugués; la información técnica disponible es mínima y no incluye parámetros, contexto ni requisitos de hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PaulZaff/sam_onnx
- Origen de la conversión: https://huggingface.co/cstr/sam2.1-hiera-tiny-ONNX

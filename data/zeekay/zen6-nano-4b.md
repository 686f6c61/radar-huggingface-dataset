# zeekay/zen6-nano-4b

## Resumen

Zen 6 Nano 4B (edición ternaria GGUF de Zeekay) es un paquete de pesos cuantizados en GGUF distribuido por el usuario `zeekay` como fork de investigación personal del modelo base `zenlm/zen6-nano-4b`, desarrollado originalmente por Zen LM y Hanzo AI. El paquete está orientado a inferencia local: el modelo de lenguaje principal ocupa 949.550.144 bytes (aproximadamente 0,95 GB) gracias a una cuantización ternaria PTQ1_0 a 1,75 bits por peso, acompañado de dos proyectores de visión alternativos (`mmproj` en BF16 y Q8_0) y un modelo borrador especulativo independiente en BF16 (DFlash2).

El pipeline declarado es `image-text-to-text`, por lo que el modelo cubre generación de texto e imágenes a texto; las etiquetas del repositorio mencionan soporte de MCP, tool calling y flujos agénticos. La ficha del Hub declara 782.004.736 parámetros de pesos completos y el nombre del modelo indica una escala nominal de 4B, aunque no se detalla la configuración exacta de capas ni la longitud de contexto. La licencia es Apache-2.0 y el conjunto de archivos suma 3.567.292.704 bytes repartidos en cuatro ficheros.

Su relevancia actual radica en la combinación de tamaño muy reducido, multimodalidad y formato ternario: permite empaquetar un LM más proyectores de visión y un drafter especulativo en menos de 4 GB, lo que abre la ejecución en portátiles, equipos sin GPU dedicada y entornos con memoria limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo Transformer multimodal con cuantización ternaria en parte de los tensores; el repositorio no detalla la arquitectura del backbone) |
| Parámetros totales | 782.004.736 (según metadatos del Hub); el nombre del modelo indica escala nominal 4B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PTQ1_0 ternario a 1,75 bits/parámetro (201 de 426 tensores) combinado con FP32 (225 tensores); proyectores de visión en BF16 y Q8_0; drafter especulativo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (main, mmproj y drafter) y complemento MLX de 4 bits en paquete separado |

Detalle de ficheros del repositorio:

| Fichero | Función | Bytes |
|---|---|---:|
| `zen6-nano-4b-DFlash2-BF16.gguf` | Borrador especulativo | 1.575.278.432 |
| `zen6-nano-4b-PTQ1_0.gguf` | Modelo de lenguaje | 949.550.144 |
| `zen6-nano-4b-mmproj-BF16.gguf` | Proyector de visión | 675.569.344 |
| `zen6-nano-4b-mmproj-Q8_0.gguf` | Proyector de visión | 366.894.784 |

## Arquitectura y entrenamiento

El repositorio no publica la arquitectura del backbone ni los datos de entrenamiento del modelo base. La información disponible se limita a la estructura de cuantización: el LM almacena 201 de sus 426 tensores en formato ternario PTQ1_0 (1,75 bits por peso) y los 225 restantes en FP32, una mezcla habitual cuando se cuantiza de forma agresiva solo una parte de las matrices y se conservan en precisión alta las capas sensibles (embeddings, normalizaciones o módulos de proyección).

Se adjunta un model card que menciona un drafter de decodificación especulativa DFlash2 en BF16 como archivo independiente, lo que indica que el flujo de inferencia previsto combina el LM cuantizado con generación especulativa para reducir latencia. También se ofrecen dos proyectores de visión (`mmproj`) en BF16 y Q8_0, seleccionables según el compromiso entre calidad y memoria. No se documentan tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones adicionales. El paquete se presenta como finetune o derivación personal del modelo canónico y se declara que la certificación de formatos emparejados queda sin verificar.

## Capacidades

- Generación de texto multimodal: entrada image-text-to-text, es decir, descripción y razonamiento sobre imágenes junto con texto.
- Tool calling y function calling, según las etiquetas del repositorio (`tool-calling`).
- Flujos agénticos y de razonamiento multi-paso, con etiquetas `agentic` y `mcp` (integración con servidores del protocolo MCP).
- Capacidades conversacionales multi-turno, según el pipeline `conversational`.
- Decodificación especulativa opcional mediante el drafter DFlash2 incluido.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente local multimodal en portátiles sin GPU: el LM completo ocupa unos 0,95 GB y el proyector Q8_0 unos 0,37 GB, de modo que el conjunto cabe fácilmente en RAM y permite consultas sobre capturas de pantalla o PDF fotografiados.
- Automatización agéntica con MCP: las etiquetas `mcp` y `agentic` apuntan a su uso como motor de un agente que consulta herramientas y servidores MCP; el reducido tamaño permite ejecutarlo en el mismo host que los servidores.
- Atención al cliente de baja latencia en entornos con recursos limitados: la combinación de cuantización ternaria y drafter especulativo permite ejecución en CPU y embebido, adecuada para despliegues de borde.
- Pipeline de extracción de información sobre documentos escaneados: el proyector de visión BF16 frente al Q8_0 permite elegir la variante según la calidad de extracción requerida.
- Copiloto de código con function calling: integración en herramientas de edición donde el modelo invoque funciones del entorno.
- Prototipado de investigación: la edición personal de Zach Kelling (Zeekay) sirve para experimentar con cuantización PTQ1_0 y decodificación especulativa sin depender de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un `eval_report.json` como archivo adjunto, pero su contenido no se ha facilitado, por lo que no es posible citar cifras.

## Requisitos de hardware

- VRAM/RAM para el LM: aproximadamente 0,95 GB para el fichero `PTQ1_0`, al que hay que añadir el espacio de contexto y el estado de ejecución del runtime.
- Proyector de visión: 0,37 GB en Q8_0 o 0,68 GB en BF16, ejecutable en CPU o GPU.
- Drafter especulativo opcional: 1,58 GB en BF16; no es necesario para la inferencia básica.
- GPU recomendadas: el paquete es lo bastante pequeño para cualquier GPU consumer moderna, incluidas tarjetas integradas; también es viable en CPU. No se especifican requisitos de A100, H100 ni RTX 4090 porque el modelo no los necesita.
- Cabe en GPU consumer de todas las generaciones a partir de unos 2 GB de VRAM libres si se carga LM y proyector; no se dispone de datos de latencia ni throughput.
- Opciones de despliegue: el runtime debe soportar el tipo de tensor `PTQ1_0`; no se detallan implementaciones concretas. El paquete MLX de 4 bits está disponible por separado para Apple Silicon.
- Especificación de verificación: `hf download zeekay/zen6-nano-4b --local-dir ./zen6-nano-4b` seguido de `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

No disponible. No se han facilitado datos de benchmarks ni configuraciones de modelos comparables en la información de referencia.

## Limitaciones y advertencias

- La cuantización ternaria agresiva (1,75 bits por peso en 201 tensores) suele degradar la calidad respecto al modelo base en precisión completa; no se han publicado métricas que cuantifiquen la pérdida.
- El repositorio advierte de que la certificación de formatos emparejados permanece sin verificar; la paridad entre los dos proyectores y el drafter no está validada.
- No se dispone de información sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento frente a alucinaciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es un fork personal de investigación sin evidencia de uso en producción.
- Requiere un runtime con soporte explícito para tensores `PTQ1_0`; los runtimes estándar GGUF sin esa extensión no podrán cargar el LM.
- Licencia Apache-2.0: uso comercial permitido, con atribución y conservación del NOTICE del proyecto original.
- El tamaño declarado en metadatos (782.004.736 parámetros) no coincide con la denominación 4B del modelo; conviene verificar la configuración real antes de dimensionar despliegues.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zeekay/zen6-nano-4b
- Modelo base canónico: https://huggingface.co/zenlm/zen6-nano-4b
- Paquete MLX de 4 bits: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Checksums SHA256: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/NOTICE
- Sitio del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo

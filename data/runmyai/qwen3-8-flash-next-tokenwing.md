# runmyai/Qwen3.8-Flash-Next-TokenWing

## Resumen

Qwen3.8-Flash-Next-TokenWing es un empaquetado listo para producción de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), preparado por runmyai para su motor de inferencia TokenWing. El modelo combina 125.000 millones de parámetros de pesos expertos con una componente n-gram de 51.000 millones, activando solo unos 6.000 millones por token, lo que lo sitúa en la categoría de modelos MoE de gran escala con coste de cómputo reducido por token.

La propuesta clave de este repositorio es la ejecución local de un modelo de 125B en hardware de gama media: según el autor, basta con 24 GB de RAM, una GPU de 6 a 8 GB de VRAM y un SSD NVMe sobre PCIe 3.0 o superior, en Windows o Linux. TokenWing logra esto decodificando qué expertos se necesitarán en cada paso y transmitiéndolos desde el SSD a memoria justo antes de usarlos, de modo que el modelo no debe caber íntegramente en RAM o VRAM. El modelo admite entradas de texto e imagen y una ventana de contexto de hasta 262.000 tokens.

Es relevante ahora porque demuestra una vía práctica de despliegue privado y offline de un modelo MoE de gran tamaño en equipos de consumo, sin depender de servicios en la nube, y porque la cuantización WV-v5 a 3,5 bits por peso reduce la huella del repositorio a unos 85 GB descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con componente n-gram, según la model card |
| Parametros totales | 125B + 51B n-gram (176.943.899.520 parámetros según metadatos del Hub) |
| Parametros activos | 6B |
| Longitud de contexto | Hasta 262.000 tokens (262k); el ejemplo de arranque usa 65.536 tokens |
| Tipos de cuantizacion | GGUF WV-v5 3,5 bits por peso (cuantización de Grawnch) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF dividido en dos archivos (.tokenwing-00001-of-00002.gguf y 00002-of-00002), más archivos auxiliares de TokenWing (correction, vram-experts.json, usage seed) y un mmproj BF16 para visión |

Datos adicionales del Hub: tamaño del repositorio 85,4 GB, 20.820 descargas, 4 likes, pipeline `image-text-to-text`, creado el 17 de noviembre de 2026 y actualizado el 25 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, de Qwen (Alibaba), y según la model card está compuesto por «muchos expertos pequeños», de los que cada token utiliza solo unos pocos. La model card indica un tamaño total de 125B más 51B n-gram y 6B activos. Esto encaja con una arquitectura MoE dispersa en la que el coste de cómputo por token es una fracción pequeña del total de parámetros.

El empaquetado de runmyai no modifica los pesos de la cuantización WV-v5 de Grawnch; solo cambia el diseño del primer archivo GGUF para que los expertos puedan leerse directamente desde el SSD. Junto a los pesos se distribuyen archivos propios de TokenWing: una «correction» (corrección), una lista de expertos que se cargan en VRAM (`vram-experts.json`) y una semilla de uso. El motor reordena la carga de expertos en streaming y, según el autor, no se omite ningún experto. El modo elástico (`--moe-stream-elastic 1`) y la opción `--moe-stream-correction` ajustan el comportamiento de streaming y la exactitud de la estimación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones de atención como decodificación especulativa o atención lineal; el único mecanismo técnico descrito en detalle es el streaming de expertos de TokenWing.

## Capacidades

- Generación de texto conversacional, con etiqueta `conversational` en el Hub.
- Entrada de imágenes junto con texto (pipeline `image-text-to-text`), mediante el proyecto multimodular `mmproj` en BF16 y la opción `--mmproj-on-demand`.
- Razonamiento y ejecución de tareas multi-paso implícitas en el tamaño del modelo, aunque la model card no documenta capacidades de tool calling, function calling ni modo de pensamiento explícito.
- Ventana de contexto de hasta 262.000 tokens, con ejemplo de uso a 65.536 tokens; las cachés KV se cuantizan a q8_0 en el comando de referencia.
- API compatible con OpenAI a través de `llama-server` en `http://localhost:8080`, lo que permite integrarlo con aplicaciones cliente de terceros.
- Ejecución completamente local, offline y privada, sin necesidad de conexión externa.
- Modo sin GPU mediante `--device none`, omitiendo la lista de expertos de VRAM.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente local sobre textos internos: con 262k tokens de contexto, el modelo puede cargar documentos extensos, manuales de producto o historiales completos de conversación sin fragmentar, y el despliegue offline evita enviar datos sensibles a terceros.
- Asistente de lectura de documentación con imágenes: al aceptar texto e imagen, puede extraer información de capturas, diagramas y esquemas junto con su explicación textual, útil en soporte técnico interno o formación.
- Estación de trabajo de desarrollo sin inferencia en nube: en un PC con 24 GB de RAM y GPU de 6-8 GB, se ejecuta con `llama-server` y API OpenAI-compatible para autocompletado, resúmenes de repositorio y consultas sobre código, manteniendo el código fuera de servicios externos.
- Automatización de back-office en entornos aislados (sanitario, jurídico, administración pública): el requisito de solo 24 GB de RAM permite desplegar en portátiles o equipos de sobremesa corporativos sin conexión, donde no se permite enviar datos a la nube.
- Análisis y resumen de expedientes largos: la ventana de 262k tokens permite procesar contratos, informes anuales o transcripciones extensas en una sola pasada, con caché KV cuantizada a q8_0 para reducir memoria.
- Asistente personal de escritorio en integrante de un IDE o cliente de chat local: la descarga de 85 GB y la ejecución sobre SSD NVMe con PCIe 3.0 o superior lo hacen viable en equipos de usuario avanzado, sin tarjeta gráfica de gama alta.
- Prototipado rápido de aplicaciones conversacionales: aprovechando la compatibilidad con la API de OpenAI, un desarrollador puede cambiar el endpoint a `localhost:8080` y probar flujos conversacionales sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, ni datos de latencia o throughput medidos. El autor menciona rendimiento «utilizable» con 24 GB de RAM y GPU de 6 a 8 GB, y que «con más memoria, va más rápido», pero no aporta cifras de tokens por segundo.

## Requisitos de hardware

- Memoria mínima sugerida: 24 GB de RAM del sistema y GPU de 6 a 8 GB de VRAM, según el autor. Por debajo de ese mínimo el modelo sigue funcionando, pero más lento.
- Almacenamiento: SSD NVMe sobre PCIe 3.0 o superior, imprescindible para el streaming de expertos. La descarga completa ocupa unos 85 GB.
- GPU recomendadas específicas: no disponible. La model card no cita modelos concretos (A100, H100, RTX 4090 ni otros).
- GPU de consumo: sí cabe, según el autor, con tarjetas de 6-8 GB de VRAM. El modelo no entra completo en VRAM (pesa 85 GB); la VRAM se usa para expertos seleccionados y caché KV.
- Despliegue: motor TokenWing (incluye `llama-server`), o la aplicación Run My AI, que configura el entorno automáticamente. Compatible con cualquier cliente que use una API OpenAI-compatible en `http://localhost:8080`. Ejecución sin GPU con `--device none`.
- Sistemas operativos: Windows y Linux.
- Latencia y throughput estimados: no disponible. El autor solo indica que el rendimiento es «utilizable» y aumenta con más memoria.
- Cachés KV: en el ejemplo de arranque se usa `-ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Los datos estructurales que sí se conocen del propio modelo son: 125B + 51B n-gram de parámetros totales, 6B activos, contexto de 262k, licencia Qwen Community License 1.0, y un peso de descarga de 85 GB en GGUF a 3,5 bits por peso.

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-TokenWing | 125B + 51B n-gram | 6B | 262k | Qwen Community 1.0 | GGUF en Hugging Face, motor TokenWing |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible | No disponible | No disponible | Qwen Community 1.0 | Modelo base referenciado en el Hub |
| Grawnch/Qwen3.8-Flash-Next-WV-v5-3.5bpw-GGUF | No disponible | No disponible | No disponible | Qwen Community 1.0 | GGUF en Hugging Face (fuente de los pesos) |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia Qwen Community License 1.0: no es una licencia permisiva estándar. Conviene revisar el texto completo en el archivo `LICENSE` del repositorio y los términos de uso en `runmyai.org/terms` antes de cualquier despliegue comercial, porque pueden existir restricciones de uso.
- El autor no es el creador del modelo: runmyai solo prepara el empaquetado para TokenWing. El soporte del modelo base corresponde a Qwen y la cuantización a Grawnch.
- Riesgo de alucinación: no se dispone de evaluaciones de fiabilidad, veracidad o calibración; en un MoE de este tamaño con cuantización a 3,5 bits, los errores de precisión pueden acumularse en tareas de razonamiento matemático o código.
- Carga del sistema: el streaming de expertos exige un SSD NVMe; con discos SATA u otros medios más lentos el rendimiento puede degradarse de forma severa.
- El mínimo declarado (24 GB de RAM y 6-8 GB de VRAM) no está respaldado por cifras de latencia ni de tokens por segundo; la experiencia real puede variar según el hardware concreto.
- Idiomas soportados no disponibles: la model card no documenta cobertura lingüística, por lo que no se puede asegurar un buen rendimiento en castellano sin prueba previa.
- Capacidades de tool calling y function calling no documentadas: no asuma soporte para agentes o llamadas a herramientas sin validarlo.
- Contexto de 262k tokens: requiere configurar correctamente las cachés KV y puede ejercer presión sobre memoria; el ejemplo oficial reduce el contexto a 65.536 tokens.
- Compatibilidad binaria: el paquete depende de TokenWing y de la distribución de archivos original; cambiar el número o el orden de los archivos GGUF puede romper el mapeo de expertos.

## Enlaces

- Hugging Face: https://huggingface.co/runmyai/Qwen3.8-Flash-Next-TokenWing
- Repositorio de cuantización de Grawnch: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v5-3.5bpw-GGUF
- Motor TokenWing: https://github.com/runmyai/tokenwing
- Documentación de inicio de TokenWing: https://github.com/runmyai/tokenwing/blob/main/docs/getting-started.md
- Releases de TokenWing: https://github.com/runmyai/tokenwing/releases/latest
- Aplicación Run My AI: https://github.com/runmyai/run-my-ai
- Descarga de Run My AI: https://runmyai.org/download
- Sitio web de runmyai: https://runmyai.org
- Documentación técnica para desarrolladores: https://runmyai.org/developers
- Términos de uso: https://runmyai.org/terms
- Testimonios: https://runmyai.org/what-people-say
- Discord: https://runmyai.org/discord
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next

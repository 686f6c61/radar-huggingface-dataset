# uixapp/lfm2.5-tiny-image-coreml

## Resumen

`uixapp/lfm2.5-tiny-image-coreml` es una conversión a Core ML del modelo experimental `m3at/LFM2.5-350M-Tiny-Image-Exp`, un modelo de generación de imágenes a partir de texto (text-to-image) de 350 millones de parámetros. El autor de la conversión es el usuario `uixapp`, mientras que el modelo original procede de `m3at` y se apoya en la familia LFM2.5. El objetivo es ejecutar generación de imágenes de 256 × 256 píxeles completamente en dispositivo (on-device) en iOS 26 o posterior, aprovechando la Apple Neural Engine.

La relevancia del modelo radica en su enfoque de despliegue: los pesos se han convertido de PyTorch a Core ML, se han compilado y archivado en formato `.aar`, lo que permite su integración directa en aplicaciones iOS sin necesidad de infraestructura de servidor. La generación de cada imagen se realiza en tres pasadas de imagen distintas más un decodificador basado en TAEF2 (licencia MIT). El tokenizador se ha reescrito en un formato binario compacto.

El repositorio ocupa 1,0 GB y está licenciado bajo LFM Open License v1.0, que restringe el uso comercial a organizaciones con una facturación anual inferior a 10 millones de dólares. El propio autor del modelo original lo describe como un experimento, por lo que se trata de un artefacto más orientado a la investigación y la validación de conceptos que a un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generación de imágenes; decodificador basado en TAEF2; el componente de texto deriva de la familia LFM2.5) |
| Parametros totales | 350M (según el nombre del modelo base) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto se distribuye compilado en Core ML; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (uso comercial limitado a organizaciones con menos de 10 M USD de ingresos anuales); decodificador TAEF2 bajo MIT |
| Formato de pesos | Core ML compilado en archivos `.aar` (Apple Archives), más `embedding.npy`, `tokenizer.bin` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original ni del pipeline completo. Se sabe que el pipeline está compuesto por una ruta de texto (`text.mlmodelc.aar` junto con `embedding.npy`), tres pasadas de imagen (`image.mlmodelc.aar`, `image_1.mlmodelc.aar`, `image_2.mlmodelc.aar`) y un decodificador (`decoder.mlmodelc.aar`) basado en TAEF2. El tokenizador se distribuye en un formato binario compacto (`tokenizer.bin`).

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La conversión realizada por `uixapp` consistió en transformar los pesos de PyTorch a Core ML con el programa proporcionado por el modelo original, compilarlos y archivarlos, además de reescribir el tokenizador en otro formato. No se documentan innovaciones técnicas adicionales ni detalles de entrenamiento en la información disponible.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con resolución de salida de 256 × 256 píxeles.
- Generación de imágenes en tres pasadas de imagen distintas sobre el dispositivo.
- Ejecución en dispositivo en iOS 26 o posterior, con soporte para Apple Neural Engine.
- Procesamiento de prompts en inglés (único idioma soportado).
- Decodificación mediante TAEF2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Generación de ilustraciones en aplicaciones iOS: el modelo puede integrarse directamente en apps nativas para iOS 26+, generando imágenes de 256 × 256 píxeles en el dispositivo sin enviar datos a servidores, lo que resulta adecuado para apps con requisitos de privacidad.
- Prototipado de IA generativa on-device: sirve como banco de pruebas para desarrolladores que quieran validar la viabilidad de pipelines text-to-image en Apple Neural Engine antes de invertir en modelos mayores.
- Generación de miniaturas y avatares: la resolución de 256 × 256 píxeles es suficiente para iconos, avatares de perfil o miniaturas de contenido, donde la latencia y la privacidad priman sobre la calidad final.
- Filtros creativos y stickers: la ejecución local permite generar stickers o elementos gráficos personalizados en tiempo real dentro de apps de mensajería o edición.
- Investigación sobre cuantización y compilación Core ML: el artefacto `.aar` sirve como referencia para estudiar el flujo de conversión PyTorch → Core ML → compilación y archivo en modelos pequeños de 350M de parámetros.
- Demostraciones educativas de text-to-image: por su tamaño reducido y su ejecución local, es útil en entornos formativos para explicar el funcionamiento de pipelines de generación de imágenes y sus etapas de texto, imagen y decodificación.
- Validación de pipelines de tres pasadas: el diseño con tres archivos de imagen independientes puede emplearse para estudiar estrategias de generación por etapas o refino iterativo en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB, y al ser un artefacto Core ML compilado, está orientado a ejecución en memoria unificada de dispositivos Apple más que a GPU dedicadas.
- GPU recomendadas: no se documentan GPU de escritorio. El destino declarado es Apple Neural Engine en dispositivos con iOS 26 o posterior.
- Compatibilidad con consumer GPU: no disponible. El formato `.aar` de Core ML no está pensado para GPUs de consumo tipo RTX 4090; su ejecución está ligada al ecosistema Apple.
- Opciones de despliegue: Core ML (archivos `.aar` compilados y archivados) en iOS 26+; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para elaborar una comparativa cuantitativa con modelos alternativos de la misma categoría. Se indica "no disponible" para parámetros, contexto, rendimiento y licencia de posibles modelos comparables, ya que no se han documentado en la información disponible.

## Limitaciones y advertencias

- El autor del modelo original lo describe como un experimento, por lo que no debe asumirse robustez de producción.
- La resolución de salida está fijada en 256 × 256 píxeles, insuficiente para muchos casos de uso profesional que requieran mayor definición.
- Solo soporta prompts en inglés; no hay evidencia de soporte multilingüe.
- Licencia LFM Open License v1.0: el uso comercial está restringido a organizaciones con menos de 10 millones de dólares de facturación anual. Las organizaciones por encima de ese umbral deben verificar los términos completos en `LICENSE.txt`.
- El decodificador TAEF2 está bajo licencia MIT, distinta de la licencia principal, lo que implica revisar ambas licencias por separado.
- Restricción de plataforma: la ejecución está ligada a Core ML y a iOS 26 o posterior, lo que limita su portabilidad a otros sistemas y frameworks.
- Riesgo de alucinación en la generación de imágenes: no se documentan evaluaciones de fidelidad al prompt ni métricas de calidad.
- Sin benchmarks publicados: no es posible comparar objetivamente su calidad frente a otros modelos text-to-image.
- El repositorio no registra descargas ni interacciones (0 descargas, 0 likes) en el momento de la consulta, lo que sugiere una adopción nula o muy reciente.

## Enlaces

- Hugging Face (modelo convertido): https://huggingface.co/uixapp/lfm2.5-tiny-image-coreml
- Modelo base original: https://huggingface.co/m3at/LFM2.5-350M-Tiny-Image-Exp
- Licencia: https://huggingface.co/uixapp/lfm2.5-tiny-image-coreml/blob/main/LICENSE.txt

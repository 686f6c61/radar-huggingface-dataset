# NTRanch/phi-4-GGUF

## Resumen

Phi-4 es un modelo de lenguaje desarrollado por Microsoft Research, publicado originalmente en diciembre de 2024. Este repositorio concreto, `NTRanch/phi-4-GGUF`, no es un modelo nuevo ni un fine-tuning: es un espejo (mirror) sin modificaciones del build GGUF en cuantización Q4_K_M de Phi-4, subido por un tercero para conservar una copia verificable del archivo. El autor lo declara explícitamente en la model card ("estate mirror", "not an NTRanch model").

Phi-4 es un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) entrenado por Microsoft sobre datos sintéticos y datos web filtrados de alta calidad, con un enfoque marcado en razonamiento matemático y de sentido común. Su relevancia radica en que ofrece un rendimiento en tareas de razonamiento cercano a modelos notablemente más grandes, manteniéndose en un rango de tamaño que permite despliegue en hardware de gama alta de consumo cuando se cuantiza.

Este repositorio en particular interesa a quien necesite el archivo GGUF Q4_K_M (9.059.261.312 bytes, sha256 `647cc7d79d19b6e40fe9849976518e12c27deb9944177577d26c0d486fc7eec2`) con una dirección de contenido verificable, apto para su uso con llama.cpp u Ollama. No aporta mejoras técnicas sobre el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), según el modelo base microsoft/phi-4 |
| Parametros totales | 14.659.507.200 (14,7 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (única incluida en este repositorio) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `phi-4-q4_k_m.gguf`, 9.059.261.312 bytes) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada. Por el modelo base se sabe que Phi-4 es un transformer decoder-only denso de aproximadamente 14,7 mil millones de parámetros. La model card de este repositorio no describe datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card de `microsoft/phi-4`, no a este espejo.

La única innovación técnica documentada aquí es de empaquetado: el archivo es el blob GGUF Q4_K_M del build de Phi-4 de la librería de Ollama, con dirección de contenido por sha256, verificado con un escaneo de admisión "gguf-radar" (resultado CLEAN) el 2026-12-13 antes de la subida. No se modificó ningún archivo.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Razonamiento matemático y de sentido común, según el posicionamiento del modelo base Phi-4.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Las capacidades de tool calling, agentes, visión o audio no están documentadas en la informacion proporcionada.
- El soporte multilingüe no está documentado en la informacion proporcionada.

## Casos de uso

- Despliegue local con Ollama: el archivo corresponde al build GGUF Q4_K_M de la librería de Ollama, por lo que puede cargarse directamente en un entorno Ollama sin conversión adicional.
- Inferencia con llama.cpp: al ser un GGUF Q4_K_M, se integra en pipelines basados en llama.cpp para generación de texto en CPU o GPU mixta.
- Archivado y verificación de artefactos: el sha256 publicado permite comprobar la integridad del archivo en cualquier descarga futura, útil en entornos con requisitos de cadena de suministro.
- Conversación multi-turno: el tag `conversational` y la naturaleza del modelo base lo orientan a asistentes de chat, aunque la ventana de contexto no está confirmada en esta ficha.
- Razonamiento matemático asistido: Phi-4 está orientado a tareas de matemáticas y razonamiento, adecuado para prototipos de resolución de problemas paso a paso.
- Evaluación comparativa local: sirve como referencia cuantizada para comparar el rendimiento de Phi-4 frente a otros modelos en el mismo hardware, sin depender de la disponibilidad del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 9,06 GB, por lo que la inferencia completa en GPU requiere algo más de 9 GB de VRAM, más el overhead de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamaño, encaja en GPUs con 12 GB o más de VRAM.
- GPU de consumo: previsiblemente cabe en tarjetas de 12-16 GB (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090), aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: Ollama (build de origen), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Este repositorio es un espejo de terceros, no una publicación oficial de Microsoft; la fuente de verdad es `microsoft/phi-4`.
- Solo contiene una cuantización (Q4_K_M); no hay versiones Q8, Q5 ni FP16 en este repositorio.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero conviene verificar los términos en el repositorio original de Microsoft.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-13); su mantenimiento futuro no está garantizado.
- Para producción, conviene descargar desde el repositorio oficial o verificar el sha256 publicado antes de usar este espejo.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/phi-4-GGUF
- Modelo base oficial: https://huggingface.co/microsoft/phi-4

# ScottIzi/layoutlmv3-cards

## Resumen

layoutlmv3-cards es un modelo de clasificación de tokens (token classification) afinado a partir de microsoft/layoutlmv3-base por el usuario ScottIzi. Su tarea es etiquetar palabras obtenidas por OCR sobre imágenes de documentos de identidad, extrayendo los campos típicos de los carnés de identidad de la República Democrática del Congo (DRC): identidad, filiación, metadatos de expedición y números de tarjeta. El modelo resuelve el problema de la extracción estructurada de información a partir de documentos escaneados, combinando información textual, posicional (bounding boxes) y visual.

La arquitectura es LayoutLMv3, un transformer multimodal que integra texto, disposición espacial e imagen. El modelo cuenta con aproximadamente 126 millones de parámetros (125.930.641 según los pesos en safetensors) y trabaja con una longitud máxima de 512 tokens. Se distribuye tanto en formato safetensors (PyTorch/transformers) como en ONNX (opset 14), lo que facilita su despliegue en entornos de inferencia sin dependencia de PyTorch.

Es relevante para desarrolladores que necesiten digitalizar y validar documentos de identidad en flujos de KYC o registro, aunque con la advertencia de que el modelo no incluye OCR propio y está entrenado sobre una familia concreta de carnés. La licencia no está especificada en la información disponible, lo que supone una limitación importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LayoutLMv3 (transformer multimodal texto + layout + imagen) |
| Parametros totales | 125.930.641 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en el procesador) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX en precisión original) |
| Idiomas soportados | fr (francés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch/transformers) y ONNX (opset 14) |

## Arquitectura y entrenamiento

El modelo se basa en LayoutLMv3, un transformer que combina embeddings de texto, embeddings de posición espacial (bounding boxes normalizadas) y parches de imagen procesados por un codificador visual. La cabeza de clasificación de tokens produce logits por token para 17 clases, que se agregan a nivel de palabra mediante voto mayoritario (majority vote). Las etiquetas son planas, sin prefijos BIO, lo que simplifica la decodificación.

El ajuste fino se realizó sobre un conjunto de datos privado de escaneos de carnés de identidad etiquetados de forma privada, partiendo de microsoft/layoutlmv3-base. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a token classification). Tampoco se documentan innovaciones técnicas adicionales más allá del uso estándar de LayoutLMv3. El modelo se exportó el 2026-12-04 y no se han publicado métricas de evaluación públicas.

## Capacidades

- Extracción de campos de documentos de identidad: etiqueta palabras OCR en 17 clases (NOM, POSTNOM, PRENOM, SEXE, DATE_NAISSANCE, LIEU_NAISSANCE, ADRESSE, ORIGINE, NOM_PERE, NOM_MERE, OFFICIER, LIEU_DELIVRANCE, DATE_DELIVRANCE, SERIAL, CODE_CI, NN, O).
- Comprensión de documentos multimodales: integra texto, disposición espacial (bounding boxes normalizadas a [0, 1000]) e imagen del documento.
- Clasificación de tokens a nivel de palabra mediante voto mayoritario sobre subwords.
- Soporte de inferencia en PyTorch (transformers) y ONNX Runtime (opset 14), con logits idénticos verificados entre ambos formatos.
- No incluye OCR propio: requiere que el usuario aporte palabras y cajas desde un motor OCR externo (Tesseract, RapidOCR, PaddleOCR, OCR en la nube, etc.).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de clasificación, no generativo).
- Capacidad multilingüe limitada al francés (idioma declarado).

## Casos de uso

- Digitalización de carnés de identidad DRC en procesos de KYC: el modelo recibe palabras y cajas de un OCR y devuelve los campos estructurados (nombre, fecha de nacimiento, número nacional), reduciendo la introducción manual de datos en onboarding de clientes.
- Validación y enriquecimiento de registros en bases de datos: a partir de escaneos existentes, se extraen campos como NOM, PRENOM y NN para contrastar con registros maestros y detectar discrepancias.
- Automatización de formularios de registro civil: el modelo etiqueta los campos de filiación (NOM_PERE, NOM_MERE, ORIGINE) para poblar formularios administrativos de forma automática.
- Extracción de metadatos de expedición para auditoría documental: identifica OFFICIER, LIEU_DELIVRANCE y DATE_DELIVRANCE, útil en verificaciones de autenticidad y trazabilidad.
- Procesamiento por lotes en pipelines documentales: al disponer de ONNX, puede integrarse en servicios de inferencia ligeros (CPU) para procesar grandes volúmenes de escaneos sin GPU.
- Sistemas de gestión de identidad en entornos con conectividad limitada: el tamaño compacto (~126 M parámetros) y la exportación ONNX permiten despliegue en infraestructura modesta, adecuado para oficinas locales o dispositivos edge.
- Enriquecimiento de archivos históricos: extracción de campos de carnés antiguos para digitalizar fondos documentales, siempre que la disposición coincida con la familia de carnés entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay métricas de evaluación públicas ("No public evaluation metrics yet").

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~126 M parámetros; en FP32 requiere aproximadamente 0,5 GB de pesos, más activaciones y el codificador visual. En la práctica, menos de 2 GB de VRAM para lotes pequeños con max_length 512 e imagen 224x224.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también tarjetas de datacenter (A100, H100) para alto throughput en lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU vía ONNX Runtime.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), y potencialmente servidores de inferencia compatibles con modelos de token classification (endpoints_compatible según los tags). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScottIzi/layoutlmv3-cards | ~126 M | 512 tokens | Token classification (carnés DRC) | no disponible | Hugging Face (safetensors + ONNX) |
| microsoft/layoutlmv3-base | ~126 M | 512 tokens | Modelo base multimodal documento | MIT (según el modelo base original) | Hugging Face |
| LayoutLMv2-base | ~200 M | 512 tokens | Modelo base multimodal documento | MIT (según modelo original) | Hugging Face |

La comparación con otros afinamientos específicos para extracción de carnés de identidad no está disponible en la información proporcionada. El modelo base microsoft/layoutlmv3-base es la referencia directa, del que este modelo hereda arquitectura y tamaño, diferenciándose por el ajuste fino sobre carnés DRC y la exportación ONNX.

## Limitaciones y advertencias

- La calidad de extracción depende en gran medida del motor OCR que alimente al modelo; un OCR deficiente degrada los resultados.
- El modelo procesa datos personales (PII) de documentos de identidad; solo debe usarse con documentos para los que se tenga autorización legal y cumpliendo la normativa de privacidad aplicable.
- Entrenado sobre una familia concreta de disposiciones de carnés; el rendimiento en otros formatos no está garantizado.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Idioma limitado al francés; no se garantiza funcionamiento en otros idiomas.
- Riesgo de alucinación: al ser un modelo de clasificación, puede asignar etiquetas incorrectas a palabras fuera de la distribución entrenada, especialmente con OCR ruidoso.
- No se han publicado métricas de evaluación, por lo que no hay evidencia cuantitativa de su precisión.
- Sesgos conocidos: no documentados en la información disponible; el dataset privado de entrenamiento podría introducir sesgos de distribución no declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScottIzi/layoutlmv3-cards
- Modelo base: https://huggingface.co/microsoft/layoutlmv3-base

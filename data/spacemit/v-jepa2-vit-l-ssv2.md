# SpacemiT/V-JEPA2-ViT-L-SSv2

## Resumen

V-JEPA2-ViT-L-SSv2 es una exportación a ONNX del modelo `facebook/vjepa2-vitl-fpc16-256-ssv2` de FAIR at Meta, publicada por SpacemiT para su plataforma RISC-V K3. Se trata de un encoder de vídeo ViT-L (24 capas) especializado en clasificación de acciones sobre el conjunto Something-Something-V2 (174 clases), que procesa clips de 16 fotogramas RGB a 256×256 y predice la clase de acción en una sola pasada sobre 2.048 tokens espacio-temporales.

El repositorio no contiene un modelo nuevo: redistribuye pesos estáticos en formato ONNX (FP16 y FP32, opset 20, 1.039 nodos) junto con el script de exportación desde safetensors, código de despliegue en C++17 y Python, y utilidades de verificación de precisión e inferencia interactiva. La ruta de clasificación tiene 353,4 millones de parámetros: encoder ViT-L de 24 capas, pooler atencional de 3 capas, cross-attention de 1 query y cabeza lineal de 174 clases.

Su relevancia radica en que habilita la inferencia de un modelo de vídeo auto-supervisado de última generación en hardware RISC-V con aceleración NPU (SpacemiT K3), mediante el Execution Provider de SpacemiT para ONNX Runtime, algo poco habitual en el ecosistema de modelos de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L (24 capas) con pooler atencional (3 capas), cross-attention de 1 query y cabeza lineal de 174 clases (V-JEPA 2) |
| Parametros totales | 353,4 M (ruta de clasificación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija: 16 fotogramas RGB 256×256, 2.048 tokens) |
| Tipos de cuantizacion | FP16 y FP32 (ONNX estático); no se incluyen cuantizaciones INT8/INT4 |
| Idiomas soportados | no disponible (modelo de visión, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20) con pesos externos `weights.bin`; script de exportación desde safetensors incluido |

## Arquitectura y entrenamiento

El modelo es un ViT-L de 24 capas que opera sobre 2.048 tokens espacio-temporales generados a partir de 16 fotogramas RGB. En la exportación ONNX, cada par de fotogramas adyacentes se empaqueta en 6 canales (`[T/2, 2*C, H, W]`), de modo que el stem `Conv3d` de parcheo no solapado de 2 fotogramas se pliega en un `Conv2d` equivalente con kernel y stride de 16, produciendo una rejilla de `8 × 16 × 16 = 2.048` tokens. La atención utiliza RoPE de 3 ejes (20 dimensiones por eje, con las 4 últimas dimensiones sin rotar), alineada con `transformers 4.57.3`. Tras el encoder, un pooler atencional de 3 capas con self-attention, una cross-attention de 1 query y una cabeza lineal producen los 174 logits de clase.

El preentrenamiento es auto-supervisado con el paradigma JEPA (Joint-Embedding Predictive Architecture) de V-JEPA 2, en el que el modelo predice representaciones latentes de regiones enmascaradas del vídeo en lugar de píxeles. La cabeza de clasificación se ajusta sobre Something-Something-V2 (dataset de `HuggingFaceM4/something_something_v2`), un benchmark centrado en semántica de movimiento temporal fino (por ejemplo, reproducción hacia delante frente a invertida). El repositorio de SpacemiT no documenta el número de tokens de entrenamiento ni detalles de RLHF/DPO; no disponible.

## Capacidades

- Clasificación de acciones en vídeo sobre 174 clases de Something-Something-V2 en una sola pasada.
- Comprensión de semántica temporal de movimiento: distingue acciones directas, inversas, estáticas y variantes finas de interacción con objetos.
- Extracción de representaciones de vídeo mediante el encoder ViT-L (útil como backbone congelado para tareas posteriores).
- Inferencia determinista con entrada fija: 16 fotogramas RGB uniformemente muestreados, redimensionado de lado corto a 292, recorte central 256×256 y normalización ImageNet.
- Ejecución en hardware RISC-V vía ONNX Runtime con el Execution Provider de SpacemiT (Plugin EP).
- No soporta texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual de clasificación.

## Casos de uso

- Análisis de acciones en vídeo en dispositivos embebidos RISC-V: el modelo corre sobre SpacemiT K3 con pesos FP16 de 676 MiB, adecuado para cámaras o robots con presupuesto de memoria limitado que necesitan reconocer acciones localmente sin nube.
- Verificación de orden temporal en grabaciones: la tarea Something-Something-V2 evalúa explícitamente acciones directas frente a invertidas, lo que permite detectar clips reproducidos al revés o manipulaciones de secuencia.
- Control de calidad en líneas de montaje: clasificar gestos de operarios (coger, soltar, empujar, apilar) a partir de clips de 16 fotogramas para auditar procesos industriales.
- Señalización y accesibilidad: reconocer gestos y acciones en vídeo para generar descripciones automáticas o disparar alertas en entornos asistidos.
- Backbone para transferencia: usar el encoder ViT-L congelado y entrenar cabezas ligeras para tareas específicas de vídeo (detección de eventos, segmentación temporal) con pocos datos etiquetados.
- Prototipado de modelos JEPA en el borde: el repositorio incluye exportador reproducible safetensors→ONNX, verificador de precisión contra PyTorch y un reproductor web interactivo, útil para validar pipelines de despliegue antes de llevarlos a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un script de verificación de precisión (`check.py`) contra la referencia PyTorch FP32, pero no reporta métricas numéricas (top-1, top-5) en la model card.

## Requisitos de hardware

- VRAM/almacenamiento: FP16 ocupa 676 MiB (modelo ONNX + `weights.bin`); FP32 ocupa 1,35 GiB. El repo completo pesa 2,2 GB.
- Plataforma objetivo: SpacemiT K3 (RISC-V) con aceleración NPU mediante el Execution Provider de SpacemiT; configuración recomendada en `configs/K3/runtime.json` (núcleos AI A100 8–15, backend Default, 8 hilos).
- GPU convencionales: no se documentan requisitos para CUDA; al ser ONNX opset 20, puede ejecutarse en ONNX Runtime con CPU o GPU siempre que el grafo sea soportado, pero no hay datos de rendimiento publicados.
- Despliegue: ONNX Runtime >= 1.31.1 con Plugin EP de SpacemiT (`libonnxruntime_ep_spacemit.so`) y `libspert.so.1` de spine-runtime; runner C++17 (`motion-ort`, opcional `motion-epc`) y CLI Python (`motion.py`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SpacemiT/V-JEPA2-ViT-L-SSv2 | 353,4 M | 16×256×256 RGB | 174 (SSv2) | MIT | ONNX (FP16/FP32) | Exportación para RISC-V K3 |
| facebook/vjepa2-vitl-fpc16-256-ssv2 | ~353 M | 16×256×256 RGB | 174 (SSv2) | no disponible en la información | safetensors (PyTorch) | Modelo base original de FAIR |
| VideoMAE V2 / ViViT-L | no disponible | clips variables | 174 (SSv2) | no disponible | PyTorch | Alternativas clásicas de clasificación de vídeo; sin datos comparativos aquí |

La comparativa cuantitativa de precisión frente a VideoMAE o ViViT no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrada rígida: solo acepta clips de 16 fotogramas a 256×256 con el preprocesado exacto (lado corto 292, recorte central, normalización ImageNet); desviarse del contrato del grafo produce resultados inválidos.
- Dominio restringido: entrenado y evaluado sobre Something-Something-V2 (acciones humanas con objetos); el rendimiento fuera de ese dominio no está documentado.
- Sin datos de precisión publicados: no hay métricas de top-1/top-5 en la model card, por lo que la calidad real debe verificarse con `check.py` contra la referencia PyTorch.
- Dependencia de runtime propietario/específico: el despliegue en K3 requiere los repositorios de SpacemiT (onnxruntime, spacemit-ep, spine-runtime), que no se incluyen en este repo.
- Riesgo de alucinación de clase: al ser un clasificador cerrado de 174 clases, siempre asigna una de ellas aunque el clip no pertenezca a ninguna; conviene umbralizar por confianza.
- Licencia MIT: permite uso comercial, pero el modelo base de Meta puede tener condiciones adicionales no reflejadas en la información disponible; conviene revisar la licencia del modelo original.
- Sesgos: no se documentan análisis de sesgo; al depender de un dataset concreto de acciones humanas, es esperable sesgo hacia las categorías y contextos sobrerrepresentados en SSv2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SpacemiT/V-JEPA2-ViT-L-SSv2
- Modelo base: https://huggingface.co/facebook/vjepa2-vitl-fpc16-256-ssv2
- ONNX Runtime de SpacemiT: https://github.com/spacemit-com/onnxruntime
- SpacemiT Execution Provider: https://github.com/spacemit-com/spacemit-ep
- SpacemiT Runtime (spine-runtime): https://github.com/spacemit-com/spine-runtime
- Dataset Something-Something-V2: https://huggingface.co/datasets/HuggingFaceM4/something_something_v2
- Paper V-JEPA 2 (FAIR at Meta, 2025): no disponible como URL en la información proporcionada

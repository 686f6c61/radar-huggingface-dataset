# torch-pointcloud/regtr.modelnet40.zi-jian-yew

## Resumen

RegTR (Registration Transformer) es un modelo de registro de nubes de puntos 3D que predice correspondencias punto a punto de extremo a extremo mediante un transformer, evitando el uso de RANSAC o descriptores locales hechos a mano. Lo desarrollan Zi Jian Yew y Gim Hee Lee (CVPR 2022), y este checkpoint concreto es una conversión a la librería `torch-pointcloud` de Arthur Dujardin, entrenada sobre el dataset ModelNet40.

El modelo resuelve el problema de estimar la transformación rígida (rotación y traslación) que alinea una nube de puntos origen con una de referencia. Con 11,4 millones de parámetros, es un modelo compacto pensado para geometría 3D, no para texto: no procesa lenguaje natural ni tokens, sino coordenadas de puntos.

Es relevante para quienes trabajan en visión 3D, robótica o reconstrucción, porque ofrece una implementación limpia y reproducible en PyTorch con pesos en safetensors y licencia MIT, integrada en un ecosistema (`torch-pointcloud`) que unifica la carga y el uso de modelos de nubes de puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para registro de nubes de puntos (RegTR) |
| Parametros totales | 11.356.946 (11,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; opera sobre conjuntos de puntos, ejemplo de 8192 puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo geometrico 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RegTR es un transformer que procesa dos nubes de puntos (origen y referencia) y predice directamente correspondencias densas entre ellas, junto con una puntuación de confianza por correspondencia. A diferencia de enfoques clásicos que dependen de descriptores locales y de RANSAC para el consenso, RegTR aprende las correspondencias de extremo a extremo y estima la transformación rígida a partir de ellas. La model card indica 1 canal de entrada y 1024 características internas.

El checkpoint está entrenado sobre ModelNet40, un dataset de formas 3D sintéticas de 40 categorías. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se empleó RLHF/DPO (no aplicable a este tipo de modelo geométrico). El modelo se distribuye como conversión del repositorio original `yewzijian/RegTR` a la librería `torch-pointcloud`.

## Capacidades

- Registro de nubes de puntos 3D: estima la transformación rígida (matriz 4x4) entre una nube origen y una de referencia.
- Predicción de correspondencias punto a punto densas con puntuaciones de confianza.
- Procesamiento de conjuntos de puntos de gran tamaño (el ejemplo de uso emplea 8192 puntos).
- Funcionamiento de extremo a extremo sin RANSAC ni descriptores manuales.
- Integración con PyTorch y la librería `torch-pointcloud` (requiere `pyg-lib`).
- No soporta generación de texto, tool calling, agentes, visión 2D ni capacidades multilingües.

## Casos de uso

- Reconstrucción 3D por escaneo múltiple: alinear varias capturas de un mismo objeto o escena tomadas desde ángulos distintos para fusionarlas en un modelo único, usando la transformación rígida que predice el modelo.
- Robótica y localización: registrar la nube de puntos captada por un sensor LiDAR o RGB-D con un mapa de referencia para estimar la pose del robot.
- Registro de escaneos industriales: alinear piezas escaneadas con su modelo CAD de referencia para control de calidad dimensional.
- Investigación en visión 3D: servir de base reproducible para comparar métodos de registro sobre ModelNet40 con métricas estándar (RRE, RTE, RMSE).
- Pipeline de aumento de datos geométricos: generar pares alineados sintéticos para entrenar o evaluar otros modelos de registro.
- Prototipado en robótica de bajo coste: al ser un modelo de 11,4 M de parámetros, cabe en GPUs modestas y permite iterar rápidamente en entornos de laboratorio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre ModelNet40 (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| RRE | 1,484 |
| RTE | 0,014 |
| RMSE | 0,013 |
| ModelLoNet/RRE | 3,932 |
| ModelLoNet/RTE | 0,087 |
| ModelLoNet/RMSE | 0,082 |

RRE = error de rotación relativa; RTE = error de traslación relativa; RMSE = error cuadrático medio de correspondencias. No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (11,4 M de parámetros); el consumo real lo domina el número de puntos procesados (el ejemplo usa 8192 puntos), no los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA compatible con `pyg-lib`; no requiere A100/H100.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso podría ejecutarse en CPU para volúmenes pequeños.
- Opciones de despliegue: PyTorch con `torch-pointcloud` y `pyg-lib` (compilado para la versión de torch y CUDA correspondiente). No se contemplan vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de registro de nubes de puntos (parámetros, contexto, rendimiento, licencia) para establecer una comparativa fiable. Se indica, por tanto, no disponible.

## Limitaciones y advertencias

- Entrenado sobre ModelNet40 (formas sintéticas de 40 categorías); su generalización a escenas reales o dominios distintos no está garantizada por la model card.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades conversacionales ni multilingües.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Requiere `pyg-lib` compilado para la versión concreta de PyTorch y CUDA, lo que puede complicar el despliegue.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del repositorio original `yewzijian/RegTR` y del dataset ModelNet40 para usos derivados.
- Sin datos sobre sesgos, robustez ante ruido o oclusiones en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/regtr.modelnet40.zi-jian-yew
- Paper REGTR: https://arxiv.org/abs/2203.14517
- Repositorio original: https://github.com/yewzijian/RegTR
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación: https://pytorch-pointcloud.org/latest/installation/

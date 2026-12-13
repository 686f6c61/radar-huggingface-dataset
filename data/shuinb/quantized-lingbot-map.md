# shuinb/Quantized-LingBot-Map

## Resumen

Quantized-LingBot-Map es una versión cuantizada del modelo LingBot-Map de Robbyant, orientada a reconstrucción 3D en streaming (streaming 3D mapping) a partir de secuencias de imágenes. El autor de la cuantización es shuinb, que publica el checkpoint calibrado junto con el código fuente y los resultados registrados. El modelo base LingBot-Map combina un codificador visual tipo DINO con cabezas de cámara y profundidad para producir mapas de puntos y trayectorias de cámara a partir de vídeo o secuencias de imágenes con nombres cronológicos.

La contribución principal es la aplicación de DSFQ (una técnica de cuantización W4A4 para capas GCT Linear) que combina rotación de Hadamard, suavizado por canales y recorte aprendido de pesos y activaciones. El checkpoint publicado cuantiza 192 capas GCT Linear, mantiene DINO en BF16 y las cabezas de cámara y profundidad en FP32, y usa almacenamiento KV en FP4 con SDPA en BF16 por defecto.

El interés actual reside en que consigue reducir el uso de memoria y mantener una precisión cercana a BF16 en tareas de reconstrucción: en TUM XYZ logra un ATE de 3,389 cm frente a 3,312 cm de BF16, muy por debajo de los 8,805 cm de una cuantización W4A4 directa sin calibración. El repositorio ocupa 1,9 GB y está bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconstrucción 3D basado en codificador visual DINO con cabezas de cámara y profundidad; capas GCT Linear cuantizadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de imágenes; se han probado 732 y 5.000 fotogramas) |
| Tipos de cuantizacion | W4A4 en 192 capas GCT Linear (DSFQ); DINO en BF16; cabezas de cámara y profundidad en FP32; KV en FP4; backend nativo S4 en GPUs SM8x y códigos de 4 bits con INT8 GEMM en el resto |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model.pt`, checkpoint empaquetado de aproximadamente 1,91 GB) |

## Arquitectura y entrenamiento

El modelo base LingBot-Map es un sistema de reconstrucción 3D en streaming que procesa imágenes de forma secuencial para estimar pose de cámara y profundidad relativa, generando mapas de puntos. La cuantización DSFQ actúa sobre las capas GCT Linear: aplica rotación de Hadamard, suavizado por canales y recorte aprendido de pesos y activaciones para permitir W4A4 con una degradación mínima. Se cuantizan 192 capas GCT Linear, mientras que el codificador DINO permanece en BF16 y las cabezas de cámara y profundidad en FP32.

La calibración se realizó con 320 fotogramas independientes de TUM desk/rpy, seis estados de streaming por bloque y 15 épocas de reconstrucción. El runtime cuantizado por defecto usa almacenamiento KV en FP4 y SDPA en BF16. El autor advierte que las secuencias XYZ e Indoor son de desarrollo y evaluación, no pruebas ciegas no vistas. La reproducibilidad de la calibración W4A4 directa está documentada en el proyecto fuente mediante el comando `python -m qmap calibrate --method w4a4`.

## Capacidades

- Reconstrucción 3D en streaming a partir de secuencias de imágenes con nombres cronológicos.
- Estimación de trayectoria de cámara (pose) y profundidad relativa por fotograma.
- Generación de mapas de puntos coloreados y paneles de visualización (RGB, profundidad y mapa de puntos).
- Exportación a PLY y generación opcional de GIF con órbita de cámara virtual sobre el mapa fijo.
- Procesamiento de secuencias largas: se han ejecutado 732 fotogramas en TUM XYZ y 5.000 fotogramas en Indoor Travel.
- Ejecución en una sola GPU visible por proceso de inferencia.
- Compatibilidad con backend nativo S4 (GPUs SM8x como RTX 3080) y backend de compatibilidad con códigos de 4 bits e INT8 GEMM en otras GPUs CUDA.
- Idiomas de documentación y soporte: inglés y chino.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso; el modelo es específico de reconstrucción 3D.

## Casos de uso

- Reconstrucción de interiores y espacios de exposición: el modelo procesa secuencias de 5.000 fotogramas (como la secuencia Indoor Travel) y genera mapas de puntos coloreados, adecuado para digitalización de showrooms y recorridos virtuales.
- Odometría visual y seguimiento de cámara: estima trayectorias con un ATE de 3,389 cm en TUM XYZ, útil para evaluar algoritmos de SLAM o como referencia en robótica móvil.
- Generación de mapas de profundidad relativa: produce profundidad por fotograma que puede servir como entrada para etapas posteriores de reconstrucción densa o segmentación.
- Despliegue en GPUs de consumo: con un pico de memoria de proceso de 5,876 GB en RTX 5090 y 5,769 GB en RTX 3080, cabe en GPUs de gama alta de consumo para prototipos y demostraciones.
- Procesamiento por lotes de secuencias largas: el rendimiento medido de 11,987 FPS mínimo y 12,477 FPS mediano en RTX 5090 sobre tres ejecuciones de 5.000 fotogramas permite procesar vídeos extensos en tiempos acotados.
- Investigación en cuantización de modelos 3D: el checkpoint y los resultados de calibración permiten reproducir y comparar W4A4 directa frente a DSFQ en tareas de reconstrucción.
- Visualización y presentación de resultados: la herramienta `qmap gallery` genera paneles, PLY y GIF en CPU a partir de una ejecución de inferencia, útil para informes técnicos y demos.

## Benchmarks y rendimiento

TUM XYZ (menor es mejor):

| Metodo | GT ATE (cm) | Translation RPE (cm) | Depth AbsRel (%) |
|---|---:|---:|---:|
| BF16 | 3,312 | 0,826 | 4,149 |
| Direct LWC/LAC W4A4 + FP4 KV | 8,805 | 3,844 | 5,600 |
| DSFQ + FP4 KV | 3,389 | 1,561 | 4,206 |

Rendimiento medido en Indoor Travel (5.000 fotogramas, sin ground truth; las métricas miden concordancia con BF16):

| Metrica | Valor |
|---|---|
| Pico de memoria de proceso (muestreado) | 5,876 GB |
| FPS minimo (RTX 5090, backend INT8) | 11,987 |
| FPS mediano (RTX 5090, backend INT8) | 12,477 |
| Pico de memoria (RTX 3080, backend nativo S4) | 5,769 GB |
| FPS (RTX 3080, backend nativo S4, 248 fotogramas) | 5,611 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,8 a 5,9 GB de pico de proceso en las pruebas registradas (RTX 5090 y RTX 3080), con entradas de 294×518.
- GPUs recomendadas: RTX 5090 (backend de compatibilidad INT8) y RTX 3080 (backend nativo S4 en SM8x); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPUs de consumo de gama alta: sí, según las mediciones en RTX 3080 y RTX 5090.
- Opciones de despliegue: el proyecto propio `qmap` (comandos `infer`, `calibrate`, `gallery`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,987 FPS mínimo y 12,477 FPS mediano en RTX 5090 con backend INT8; 5,611 FPS en RTX 3080 con backend nativo S4. Los GIFs de órbita no representan la velocidad de reconstrucción en línea.
- Requisitos adicionales: el backend nativo S4 requiere el CUDA toolkit y CUTLASS; cada proceso de inferencia usa una sola GPU visible (`CUDA_VISIBLE_DEVICES`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (TUM XYZ ATE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quantized-LingBot-Map (DSFQ) | no disponible | no disponible | 3,389 cm | Apache-2.0 | Hugging Face (shuinb) |
| LingBot-Map (BF16, base) | no disponible | no disponible | 3,312 cm | Apache-2.0 | Hugging Face (robbyant) |
| Direct LWC/LAC W4A4 + FP4 KV | no disponible | no disponible | 8,805 cm | no disponible | Referencia en la model card |

No se dispone de datos de otros modelos de reconstrucción 3D comparables en la información proporcionada.

## Limitaciones y advertencias

- Las secuencias TUM XYZ e Indoor son de desarrollo y evaluación, no pruebas ciegas no vistas; los resultados pueden no generalizar a dominios nuevos.
- La cuantización W4A4 introduce una degradación medible: el ATE sube de 3,312 a 3,389 cm y el RPE de traducción de 0,826 a 1,561 cm frente a BF16.
- El recorte de confianza de profundidad y las visualizaciones aplican postprocesado (por ejemplo, eliminación del 20 % inferior de confianza por fotograma); los paneles RGB/profundidad no están enmascarados.
- El modelo es específico de reconstrucción 3D: no ofrece generación de texto, razonamiento, código ni tool calling.
- Idiomas soportados limitados a inglés y chino en documentación y soporte.
- El backend nativo S4 requiere CUDA toolkit y CUTLASS, lo que añade complejidad de despliegue.
- Las métricas de Indoor miden concordancia con BF16, no precisión absoluta frente a ground truth.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar los términos de atribución del modelo base y los archivos LICENSE y NOTICE.
- Riesgo de alucinación geométrica: como todo sistema de reconstrucción, puede generar mapas de puntos con artefactos en regiones de baja textura o profundidad poco fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shuinb/Quantized-LingBot-Map
- Repositorio de datos previo: https://huggingface.co/datasets/shuinb/Quantized-LingBot-Map
- Código y instrucciones en GitHub: https://github.com/shuinb/Quantized-LingBot-Map
- Instrucciones de instalación: https://github.com/shuinb/Quantized-LingBot-Map#install
- Documentación de visualización: https://github.com/shuinb/Quantized-LingBot-Map/blob/main/docs/visualization.md
- Modelo base LingBot-Map: https://huggingface.co/robbyant/lingbot-map
- Repositorio del modelo base: https://github.com/Robbyant/lin

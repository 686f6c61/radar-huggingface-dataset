# whuanle/Maomi-OCR-CPU

## Resumen
Maomi-OCR-CPU es una colección de modelos GGUF cuantizados para OCR (reconocimiento óptico de caracteres) orientada a inferencia exclusivamente en CPU mediante llama.cpp. El repositorio, publicado por el usuario whuanle, agrupa seis variantes derivadas de modelos base distintos: PaddleOCR-VL-1.8, PaddleOCR-VL-1.6, OvisOCR2, OvisOCR3, MiniCPM-OCR-1.0 y Sangfor-OCR, cada una con sus pesos de lenguaje y su codificador visual emparejados.

El objetivo del proyecto es ofrecer una alternativa ligera y sin GPU para tareas de OCR sobre regiones de texto ya recortadas, con pesos que van de los 643 MB (OvisOCR3) a los 1.209 MB (Sangfor-OCR) una vez cuantizados. El modelo base declarado en el Hub es ATH-MaaS/OvisOCR2, con 752.167.744 parámetros en los metadatos, aunque el repositorio incluye múltiples familias.

Es relevante porque demuestra que tareas de OCR de alta precisión (tasas de error de carácter en torno al 2-3 % en muestras de OmniDocBench) pueden ejecutarse en CPU de escritorio con latencias de cientos de milisegundos por imagen, sin depender de aceleradores gráficos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multimodal image-text-to-text (codificador visual + modelo de lenguaje), empaquetado en GGUF para llama.cpp |
| Parámetros totales | 752.167.744 (metadatos del Hub, modelo base ATH-MaaS/OvisOCR2) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración utilizada en los ejemplos de llama-server) |
| Tipos de cuantización | Q4_K_M (mayoría de variantes) y Q5_K_M (PaddleOCR-VL-1.6); codificador visual en Q8_0 |
| Idiomas soportados | No disponible (la muestra de evaluación incluye texto en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos por variante: pesos de lenguaje y mmproj del codificador visual) |

## Arquitectura y entrenamiento
Cada subdirectorio contiene un par de archivos GGUF: el modelo de lenguaje cuantizado (Q4_K_M o Q5_K_M) y el codificador visual en formato mmproj Q8_0, que deben cargarse de forma emparejada. La arquitectura subyacente es la de los modelos base originales (PaddleOCR-VL, OvisOCR, MiniCPM-OCR, Sangfor-OCR), todos ellos modelos multimodales de tipo image-text-to-text; no se detallan en la información disponible los detalles de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal del repositorio no está en la arquitectura sino en el proceso de cuantización y empaquetado para CPU: se ofrecen manifiestos SHA-256 por variante, scripts de descarga y ejecución (`tools/run_cpu.py`), y configuraciones de llama-server con `--device none -ngl 0 --no-mmproj-offload` para forzar la ejecución íntegra en CPU. El autor documenta una reducción de tamaño del 48,3 % al 62,7 % respecto a los GGUF sin cuantizar.

## Capacidades
- Reconocimiento de texto en imágenes recortadas (regiones de texto ya segmentadas), con salida en texto plano.
- Procesamiento de imágenes en chino e inglés según la muestra de evaluación publicada.
- Soporte de múltiples imágenes por petición para amortizar el tiempo de carga del modelo.
- Interfaz compatible con la API de chat completions de llama-server (`/v1/chat/completions`) con contenido multimodal base64.
- Inferencia determinista con temperatura 0 y semilla fija.
- No incluye detección de layout, orden de lectura de página completa ni reconstrucción de tablas o fórmulas: esas tareas requieren pasos adicionales externos.

## Casos de uso
- Digitalización de documentos escaneados en servidores sin GPU: se recortan las regiones de texto con un detector de layout externo y se envían al modelo en CPU, obteniendo texto plano con tasas de error de carácter en torno al 2-3 %.
- Extracción de texto de capturas de pantalla en aplicaciones de escritorio: el modelo OvisOCR3 (643 MB) se ejecuta en un portátil con CPU moderna y latencias medianas de unos 400 ms por imagen.
- Pipelines de OCR por lotes en entornos con restricciones de hardware: el script `run_cpu.py` acepta varias imágenes por invocación para amortizar la carga del modelo.
- Procesamiento de facturas y formularios ya segmentados: tras un paso de detección de campos, cada recorte se pasa al modelo con el prompt adecuado (`OCR:` o `Text Recognition:` según la variante).
- Integración en servicios locales compatibles con la API de OpenAI: llama-server expone `/v1/chat/completions`, lo que permite sustituir llamadas a APIs en la nube por inferencia local.
- Evaluación y selección de variantes OCR: el repositorio incluye métricas comparativas de seis modelos sobre 15 regiones de OmniDocBench, útil para elegir la variante con mejor relación tamaño/precisión.
- Automatización de accesibilidad: extracción de texto de imágenes para lectores de pantalla en entornos de escritorio con CPU.

## Benchmarks y rendimiento
El autor publica una comparativa propia sobre 15 regiones de texto en chino e inglés extraídas de OmniDocBench, midiendo tasa de error de carácter (CER), coincidencias exactas sobre 15 y latencia mediana en CPU (Intel Core i5-13600KF, 8 hilos, llama.cpp b13304, temperatura 0, máximo 96 tokens).

| Modelo | Tamaño GGUF (MB) | Reducción | CER | Exactos / 15 | Latencia 1.ª ronda (ms) | Latencia 2.ª ronda (ms) |
|---|---:|---:|---:|---:|---:|---:|
| PaddleOCR-VL-1.8 | 1817,5 → 897,8 | 50,6 % | 2,28 % → 2,28 % | 9 → 9 | 1787 → 1803 | 1585 → 1882 |
| Sangfor-OCR | 2624,6 → 1209,2 | 53,9 % | 1,87 % → 1,87 % | 11 → 11 | 731 → 802 | 662 → 807 |
| OvisOCR3 | 1721,7 → 642,9 | 62,7 % | 2,07 % → 2,07 % | 10 → 10 | 848 → 405 | 558 → 396 |
| OvisOCR2 | 1724,1 → 645,2 | 62,6 % | 3,32 % → 2,90 % | 7 → 8 | 858 → 611 | 577 → 340 |
| MiniCPM-OCR-1.0 | 2417,3 → 1145,9 | 52,6 % | 2,28 % → 2,28 % | 9 → 9 | 3543 → 4006 | 2643 → 2948 |
| PaddleOCR-VL-1.6 | 1817,5 → 939,0 | 48,3 % | 6,22 % → 6,22 % | 11 → 11 | 1821 → 2497 | 1604 → 1844 |

Advertencias del autor: la muestra es pequeña (15 regiones), se usó para selección y validación a la vez, no hay evaluación de generalización independiente y no se probaron tablas, fórmulas ni layout de página completa. La comparación de Sangfor-OCR usa una conversión F16 GGUF desde los pesos originales en Safetensors, no FP32 directo.

## Requisitos de hardware
- Inferencia íntegramente en CPU: las configuraciones de ejemplo usan `--device none -ngl 0 --no-mmproj-offload`, sin descarga a GPU.
- Espacio en disco: el repositorio completo ocupa 5,5 GB; cada variante individual requiere entre 643 MB y 1.209 MB (suma de pesos de lenguaje y codificador visual).
- CPU de referencia: Intel Core i5-13600KF con 8 hilos, latencias medianas de 396 ms (OvisOCR3) a 2.948 ms (MiniCPM-OCR-1.0) por imagen.
- Memoria RAM: no se especifica en la información disponible; el tamaño de los pesos sugiere que cabe en equipos con 8 GB o más.
- No requiere GPU; compatible con cualquier CPU x86-64 o ARM soportada por llama.cpp.
- Despliegue mediante llama.cpp b13304 (llama-server) y llama.cpp CPU; el script incluido `tools/run_cpu.py` automatiza descarga, verificación SHA-256, arranque del servidor y apagado.
- Throughput y latencia estimados: ver tabla de benchmarks (latencia mediana de 340 a 4.006 ms por imagen según variante y ronda).

## Comparativa con modelos similares
La comparativa natural es entre las propias variantes incluidas en el repositorio, todas cuantizadas para CPU:

| Modelo | Tamaño GGUF (MB) | CER | Exactos / 15 | Latencia mediana (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| Sangfor-OCR | 1209,2 | 1,87 % | 11 | 662-807 | Apache 2.0 (repositorio) |
| OvisOCR3 | 642,9 | 2,07 % | 10 | 396-558 | Apache 2.0 (repositorio) |
| PaddleOCR-VL-1.8 | 897,8 | 2,28 % | 9 | 1585-1882 | Apache 2.0 (repositorio) |
| MiniCPM-OCR-1.0 | 1145,9 | 2,28 % | 9 | 2643-2948 | Apache 2.0 (repositorio) |
| OvisOCR2 | 645,2 | 2,90-3,32 % | 7-8 | 340-611 | Apache 2.0 (repositorio) |
| PaddleOCR-VL-1.6 | 939,0 | 6,22 % | 11 | 1604-2497 | Apache 2.0 (repositorio) |

OvisOCR3 destaca por la mejor relación tamaño/precisión/latencia; Sangfor-OCR obtiene la menor tasa de error a costa de casi el doble de tamaño. No se dispone de comparación con modelos OCR de la nube o con otras alternativas fuera del repositorio.

## Limitaciones y advertencias
- El modelo está diseñado para regiones de texto ya recortadas; no realiza detección de layout, orden de lectura de página completa, tablas ni fórmulas.
- La evaluación se basa en 15 regiones de OmniDocBench, con selección y validación sobre la misma muestra; no hay evaluación de generalización independiente.
- Los resultados de latencia dependen de la máquina, la carga de fondo y el tipo de entrada; el autor advierte que la E/S de disco y otros procesos pueden afectar las mediciones.
- El modelo base declarado en el Hub (ATH-MaaS/OvisOCR2) no coincide con todas las variantes incluidas; conviene verificar qué variante se está usando.
- Idiomas soportados no documentados formalmente; la muestra de evaluación es bilingüe chino-inglés.
- Riesgo de alucinación en texto ambiguo o imágenes de baja calidad no cuantificado en la información disponible.
- La licencia Apache 2.0 del repositorio no necesariamente cubre los pesos de todos los modelos base; conviene revisar la licencia de cada modelo original.
- La variante Sangfor-OCR se comparó usando una conversión F16 GGUF desde Safetensors, no FP32 directo, lo que puede introducir diferencias respecto a la referencia original.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/whuanle/Maomi-OCR-CPU
- llama.cpp b13304 (CPU): https://github.com/ggml-org/llama.cpp/releases/tag/b13304
- Pesos originales PaddleOCR-VL-1.8 GGUF: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8-GGUF/tree/160d75aebaf1c56c6bd3b8b195e14d2a2b9b52a2
- Pesos originales PaddleOCR-VL-1.6 GGUF: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6-GGUF/tree/511b09642bb324401f15f97cc23bc67e8f0a291d
- Pesos originales OvisOCR3 GGUF: https://huggingface.co/mradermacher/OvisOCR3-GGUF/tree/041e883c46e3fe2bbe0a8d7d9bdc73571f6f769a
- Pesos originales OvisOCR2 GGUF: https://huggingface.co/bartowski/ATH-MaaS_OvisOCR2-GGUF/tree/ab22420f3d44201d3aa5a62ca49a665a46b507e9
- Pesos originales MiniCPM-OCR-1.0 GGUF: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-gguf/tree/0133ad8db635210441a55dcf421e25bfb9915142
- Sangfor-OCR en ModelScope: https://modelscope.cn/models/zzxxhh0908/Sangfor-OCR
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench/tree/aa1ee96d106dbe53d0ae59474d75c6e6d9b53fec

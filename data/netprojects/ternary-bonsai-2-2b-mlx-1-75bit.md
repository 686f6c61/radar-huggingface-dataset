# netprojects/Ternary-Bonsai-2-2B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-2B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo prism-ml/Ternary-Bonsai-2-2B-mlx-2bit, desarrollado originalmente por PrismML y redistribuido por netprojects. El modelo es ternario: cada peso empaquetado vale -1, 0 o +1 multiplicado por una escala por grupo. PrismML almacena esos pesos como códigos de 2 bits; este reempaquetado almacena 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16), reduciendo la descarga un 7% (1,11 GB frente a 1,20 GB) y las capas empaquetadas un 22%.

No se recuantiza nada: los pesos empaquetados son exactamente los originales y los 32 primeros tokens greedy coincidieron con el modelo original en la comprobación del autor. Todas las cifras de calidad del modelo original aplican sin cambios. Está orientado a Apple silicon mediante la librería mlx-ternary-pack y soporta entrada de imagen y texto (image-text-to-text) con torre de visión intacta.

Es relevante porque demuestra que el empaquetado ternario a 1,75 bits puede reducir el tamaño en disco sin degradar la calidad, algo crítico para desplegar modelos multimodales de 2 mil millones de parámetros (nombre conjetural según el ID) en dispositivos con memoria unificada limitada como los Mac con Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (base: Ternary-Bonsai-2-2B; codificación ternaria -1/0/+1 con escala por grupo) |
| Parametros totales | No disponible (el recuento del hub es 2B sin verificar; no se infiere tamaño de pesos ni VRAM) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternario empaquetado 1,75 bits (5 pesos por byte) y 2 bits (original MLX); modos de ejecución small, fast y stock |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 1,11 GB en repo; 150 capas empaquetadas |

## Arquitectura y entrenamiento

El modelo es ternario: cada peso empaquetado se representa como -1, 0 o +1 multiplicado por una escala por grupo almacenada en fp16. El reempaquetado de netprojects cambia únicamente la disposición de bits en disco —5 pesos por byte frente a los códigos de 2 bits de PrismML— manteniendo capas empaquetadas reducidas un 22% mientras otras partes como la torre de visión y las capas de normalización se conservan sin cambios. El repositorio incluye 150 capas empaquetadas y un manifiesto trit-manifest.json con SHA-256 por archivo y tensor para verificar la copia.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El modelo soporta tres modos de ejecución con los mismos archivos: small (pesos empaquetados en memoria), fast (desempaquetado a 2 bits sin offset con kernels propios) y stock (capas 2-bit de MLX para salida idéntica al 2-bit original). Las modos small y fast pueden elegir una palabra distinta en empates prácticamente iguales en respuestas largas. El informe técnico asociado se titula "When Does Packing Ternary Weights Pay Off? Dense and Mixture-of-Experts Models on Apple Silicon".

## Capacidades

- Generación de texto conversacional en el flujo MLX.
- Entrada de imagen a texto (pipeline image-text-to-text), con torre de visión intacta, mediante subcomando vlm-generate.
- Modos de razonamiento/ejecución small, fast y stock seleccionables por modo o variable de entorno MLX_TERNARY_MODE.
- Servidor compatible con OpenAI mediante mlx-ternary-pack server.
- Verificación bit a bit mediante mlx-ternary-pack verify con hashes SHA-256.
- Integración con mlx-lm (0.32.2 o superior) usando el runtime embebido en el repo (trust-remote-code).
- No se documenta soporte de tool calling, agentes, multilingüismo ni modo de pensamiento en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el reempaquetado reduce la descarga de 1,20 GB a 1,11 GB y el modo small minimiza la memoria en uso sobre memoria unificada.
- Procesamiento de imágenes en local con el subcomando vlm-generate para descripción y preguntas sobre imágenes con el modelo original intacto.
- Servidor local compatible con OpenAI: desplegar el modelo como endpoint local para clientes que ya usan la API de OpenAI en aplicaciones de escritorio.
- Desarrollo y prototipado conversacional: uso de mlx-ternary-pack chat para pruebas rápidas en Apple silicon sin necesidad de GPU dedicada.
- Verificación de integridad en entornos auditados: usar mlx-ternary-pack verify y trit-manifest.json para validar que cada tensor coincide con el original.
- Experimentación con inferencia cuantizada: tres modos (small/fast/stock) permiten comparar memoria, velocidad y salida exacta del 2-bit original sobre los mismos pesos.
- Integración en pipelines MLX existentes con mlx-lm 0.32.2+, usando el runtime embebido mlx_ternary_pack_model.py cuando no se instala el paquete completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica únicamente que las 150 capas empaquetadas se verificaron bit a bit frente al original (0 diferencias) y que los 32 primeros tokens greedy coincidieron en su comprobación.

## Requisitos de hardware

- VRAM estimada: no disponible. No se infiere a partir del recuento de parámetros del hub. El repo pesa 1,11 GB.
- Orientado a Apple silicon; las GPU CUDA (A100, H100, RTX 4090) no se mencionan como soportadas en la información disponible.
- Modos de memoria: small (minimiza memoria manteniendo pesos empaquetados), fast (memoria aproximadamente igual a la build 2-bit), stock (capas 2-bit de MLX).
- Despliegue: mlx-ternary-pack (generate, chat, server, vlm-generate, verify) o mlx-lm 0.32.2+ con trust-remote-code y variable MLX_TERNARY_MODE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Peso / disco | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2-2B-mlx-1.75bit | 1,11 GB (1,75 bits, 150 capas empaquetadas) | MLX safetensors | Apache-2.0 | HF (75 descargas) |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | 1,20 GB (2 bits) | MLX safetensors | Apache-2.0 | HF (modelo base) |

No se dispone de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modo small y fast suman en un orden diferente que las capas 2-bit de MLX, por lo que en respuestas largas pueden elegir otra palabra en empates casi idénticos; usar stock para salida idéntica al original.
- Los flujos con mlx-ternary-pack (incluido vlm-generate) requieren instalar el paquete; sin él solo se soporta texto vía mlx-lm con trust-remote-code.
- Los datos de idiomas no están disponibles, por lo que no debe asumirse cobertura multilingüe.
- Sesgos, riesgo de alucinación y límites de contexto no se documentan en la información disponible; al ser un reempaquetado, cualquier sesgo o limitación proviene del modelo original.
- El recuento de parámetros del hub no está verificado y no debe usarse para estimar moles de pesos o VRAM.
- Licencia Apache-2.0: se conservan el aviso y la licencia originales de PrismML en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-2B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Repositorio mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico: https://doi.org/10.5281/zenodo.25680871
- Sitio del autor: https://netprojects.com

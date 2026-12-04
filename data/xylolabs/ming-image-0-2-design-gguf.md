# Xylolabs/Ming-Image-0.2-Design-GGUF

## Resumen

Ming-Image-0.2-Design-GGUF es una conversión al formato GGUF del modelo de generación de imágenes Ming-Image-0.2-Design, desarrollado originalmente por inclusionAI y cuantizado por Xylolabs. Se trata de un modelo de texto a imagen basado en un transformer de difusión (DiT) que incorpora como codificador de texto Ling-mini-2.0, un modelo MoE, junto con su conector, proyecciones y torre de visión. El repositorio empaqueta tanto el DiT como el codificador de texto en múltiples niveles de cuantización para su uso en entornos con recursos limitados.

La relevancia de esta versión radica en que permite ejecutar un modelo de imagen de 6.154.901.056 parámetros en herramientas de consumo como ComfyUI o stable-diffusion.cpp, sin necesidad de GPU de datacenter, gracias a archivos que van desde 2,65 GB (DiT Q2_K) hasta 12,31 GB (DiT BF16). El VAE no está incluido y debe descargarse por separado desde Comfy-Org.

La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial. El repositorio tiene 110,5 GB de tamaño total y ha acumulado 1.304 descargas desde su publicación el 27 de noviembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con codificador de texto MoE (Ling-mini-2.0) |
| Parámetros totales | 6.154.901.056 |
| Parámetros activos | no disponible (el codificador de texto es MoE, pero no se detalla el número de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (DiT y codificador de texto por separado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors para el VAE externo) |

## Arquitectura y entrenamiento

El modelo combina un transformer de difusión (DiT) para la generación de imágenes con un codificador de texto basado en Ling-mini-2.0, un modelo de mezcla de expertos (MoE) que incluye conector, proyecciones y torre de visión. La conversión a GGUF fusiona las proyecciones Q/K/V del DiT en un único tensor y renombra los tensores al diseño de ComfyUI. El VAE se distribuye aparte en `ming_image_vae_bf16.safetensors`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original de inclusionAI está truncada en la información proporcionada, por lo que no se pueden detallar innovaciones de entrenamiento.

## Capacidades

- Generación de texto a imagen con resolución de 1024 x 1024 (según los experimentos de precisión reportados).
- Renderizado de texto en las imágenes generadas: la model card incluye una comprobación OCR sobre 18 imágenes, con 15 a 17 aciertos según la cuantización.
- Integración con ComfyUI mediante los nodos Unet Loader (GGUF) y CLIPLoader (GGUF) con tipo `qwen_image`.
- Ejecución en stable-diffusion.cpp mediante el script DGL incluido, con el schedule original de 11 pasos a flow shift 6.
- Soporte de cuantizaciones agresivas (hasta Q2_K) con degradación medible y documentada.
- No se documentan capacidades de tool calling, agentes ni multilingüismo.

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de consumo: con el DiT Q4_K_M (4,13 GB) y el codificador de texto Q4_K_M (11,82 GB) se puede montar un pipeline completo en una GPU de 24 GB, útil para ilustración y prototipado rápido.
- Creación de assets para diseño gráfico: el modelo está orientado a "Design" y mantiene buena fidelidad de texto en las imágenes (17/18 en Q4_K_M y Q5_K_M), lo que lo hace adecuado para carteles, banners y mockups con texto legible.
- Integración en flujos ComfyUI existentes: al usar el workflow oficial de Comfy-Org para Ming Image, se puede insertar en pipelines de generación por lotes con control de seeds y resolución.
- Despliegue en entornos sin GPU de datacenter: la versión Q2_K del DiT (2,65 GB) permite experimentar en hardware muy limitado, aceptando la pérdida de calidad documentada (error relativo 0,2523 frente a BF16).
- Investigación sobre cuantización: la tabla de precisión con LPIPS, PSNR y error relativo L2 por paso de muestreo sirve como referencia para estudiar el impacto de la cuantización en modelos de difusión.
- Generación de imágenes por línea de comandos: el script `ming-image-0.2-txt2img.dgl` para stable-diffusion.cpp permite automatizar la generación en servidores sin interfaz gráfica.
- Comparación de codificadores de texto cuantizados: los archivos TE permiten aislar el efecto de la cuantización del codificador frente al del DiT en la calidad final.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente a BF16 sobre 16 prompts a 1024 x 1024 con seeds 42 y 43 (32 imágenes). El error es la L2 relativa de la predicción del DiT en cada uno de los 11 pasos de muestreo; LPIPS y PSNR comparan la imagen final con su equivalente BF16 en stable-diffusion.cpp. Dos ejecuciones BF16 que solo difieren en el kernel de atención obtienen un LPIPS de 0,0339, lo que sirve de referencia de ruido.

| Cuantización | Parte | Tamaño | Error vs BF16 | LPIPS | PSNR | Texto (OCR) |
|---|---|---:|---:|---:|---:|---:|
| BF16 | DiT | 12,31 GB | 0 (referencia) | - | - | 15/18 |
| Q8_0 | DiT | 6,66 GB | 0,0137 | 0,0508 | 28,21 dB | 15/18 |
| Q6_K | DiT | 5,55 GB | 0,0346 | 0,0559 | 26,63 dB | 16/18 |
| Q5_K_M | DiT | 5,14 GB | 0,0465 | 0,0841 | 24,48 dB | 17/18 |
| Q4_K_M | DiT | 4,13 GB | 0,0842 | 0,1434 | 20,01 dB | 17/18 |
| Q3_K_M | DiT | 3,41 GB | 0,1438 | 0,1748 | 19,03 dB | 17/18 |
| Q2_K | DiT | 2,65 GB | 0,2523 | 0,2792 | 16,12 dB | 15/18 |
| Q8_0 | Text encoder | 19,31 GB | 0,0239 | 0,0661 | 26,94 dB | 15/18 |
| Q6_K | Text encoder | 15,60 GB | 0,0250 | 0,0617 | 25,95 dB | 16/18 |
| Q5_K_M | Text encoder | 14,25 GB | 0,0263 | 0,0514 | 26,68 dB | 14/18 |
| Q4_K_M | Text encoder | 11,82 GB | 0,0319 | 0,0739 | 24,45 dB | 17/18 |
| Q3_K_M | Text encoder | 9,62 GB | 0,0442 | 0,0871 | 23,17 dB | 16/18 |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: para el pipeline completo hay que sumar DiT y codificador de texto. Con Q4_K_M en ambos se necesitan aproximadamente 16 GB; con Q8_0 en ambos, unos 26 GB; con BF16 en el DiT y Q8_0 en el TE, más de 31 GB.
- GPU recomendadas: RTX 4090 (24 GB) permite Q4_K_M o Q5_K_M en ambos componentes; A100 40/80 GB y H100 para BF16 o Q8_0.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores. La combinación Q2_K (2,65 GB) + TE Q3_K_M (9,62 GB) ronda los 12 GB, viable en una RTX 3060 de 12 GB con margen ajustado.
- Opciones de despliegue: ComfyUI v0.46.0 o superior con ComfyUI-GGUF (PR #486 para el codificador de texto), y stable-diffusion.cpp master-1141-e637c7b o superior con el script DGL incluido.
- Latencia y throughput: no disponible. El pipeline usa 11 pasos de muestreo a flow shift 6.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-GGUF (este) | 6.154.901.056 | no disponible | MIT | GGUF | Hugging Face |
| Ming-Image-0.2-Design (base) | 6.154.901.056 | no disponible | MIT | safetensors | Hugging Face (inclusionAI) |
| Abiray (quants alternativos del mismo base) | 6.154.901.056 | no disponible | MIT | GGUF | Hugging Face |

No se dispone de información sobre otros modelos de texto a imagen comparables en la búsqueda web proporcionada. La comparación con Abiray se limita a los quants del mismo modelo base, que aparecen en la tabla de precisión con tamaños mayores y errores ligeramente superiores en varios niveles (por ejemplo, Abiray Q4_K_M DiT: 5,24 GB, error 0,0839; este Q4_K_M: 4,13 GB, error 0,0842).

## Limitaciones y advertencias

- El VAE no está incluido en el repositorio; es obligatorio descargarlo por separado desde Comfy-Org, lo que añade un paso de configuración y un archivo adicional.
- El codificador de texto requiere ComfyUI-GGUF con el PR #486, que puede no estar fusionado en la versión estable; sin él, la carga falla.
- La cuantización Q2_K presenta un error relativo de 0,2523 y un PSNR de 16,12 dB, con degradación visible; no es recomendable para producción.
- El schedule real del pipeline son 11 pasos a flow shift 6, aunque la model card original indica 12; usar 12 introduce un paso de longitud cero.
- No se documentan sesgos conocidos, pero al ser un modelo de generación de imágenes puede reproducir estereotipos presentes en sus datos de entrenamiento.
- Riesgo de alucinación visual: el texto renderizado en las imágenes no siempre es correcto (hasta 4 fallos de 18 en algunas cuantizaciones).
- No hay información sobre idiomas soportados ni sobre el comportamiento del codificador de texto en castellano.
- La licencia MIT permite uso comercial, pero se recomienda revisar el LICENSE copiado en el repositorio para confirmar que no hay cláusulas adicionales del modelo base.
- El repositorio ocupa 110,5 GB; descargar solo los archivos necesarios para evitar consumo excesivo de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- VAE: https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- PR #486 de ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/pull/486
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

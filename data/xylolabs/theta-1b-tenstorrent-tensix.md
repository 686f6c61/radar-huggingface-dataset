# Xylolabs/theta-1b-Tenstorrent-Tensix

## Resumen

Theta-1B es un checkpoint de 1.000 millones de parametros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no procesa texto ni imagenes: codifica los pesos de otras redes neuronales en un espacio latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales. El checkpoint base fue entrenado sobre 50.000 modelos de pesos abiertos seleccionados de mas de 3,2 millones disponibles en Hugging Face.

La ficha que nos ocupa, `theta-1b-Tenstorrent-Tensix`, es una exportacion cuantizada del checkpoint base `weightspacelabs/theta-1b` realizada por Xylolabs para el hardware Tensix de Tenstorrent. Incluye los pesos de las 128 matrices lineales del transformer (encoder y decoder) empaquetados en formato de tile `bfloat8_b` (`bfp8-packed/`, 1,11 GB) y `bfloat4_b` (`bfp4-packed/`, 0,66 GB), mientras que las capas AdaLN, las proyecciones de E/S, las capas del sampler y la tabla LAPE (`preprocessing/lape.safetensors`) permanecen sin cuantizar.

Su relevancia radica en que demuestra un flujo completo de cuantizacion post-entrenamiento orientado a aceleradores Tensix con verificacion de paridad de pesos frente al checkpoint original, y en que el modelo base abre una linea de trabajo poco explorada: el aprendizaje y la optimizacion directamente en el espacio de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de espacio de pesos (autoencoder: encoder + decoder, 128 matrices lineales) |
| Parametros totales | 1.000 millones (checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (`bfp8-packed/`), bfloat4_b (`bfp4-packed/`), tile-packed para Tensix |
| Idiomas soportados | no disponible (el modelo no opera sobre texto) |
| Licencia | MIT |
| Formato de pesos | safetensors tile-packed (bfp8-packed, bfp4-packed) + `preprocessing/lape.safetensors` |

## Arquitectura y entrenamiento

Theta-1B es un transformer autoencoder de espacio de pesos. El encoder comprime las matrices de pesos de una red neuronal objetivo en un vector latente compacto y diferenciable; el decoder reconstruye los pesos a partir de ese latente. El checkpoint cubre 128 matrices lineales de transformer (encoder y decoder), y las capas de normalizacion adaptativa (AdaLN), proyecciones de entrada/salida, capas del sampler y la tabla LAPE quedan fuera del proceso de cuantizacion.

El checkpoint base fue entrenado con 50.000 modelos de pesos abiertos curados a partir de mas de 3,2 millones de modelos de Hugging Face. El modelo aprende unicamente a reconstruir pesos, pero emergen capacidades utiles: modelos relacionados se agrupan en el espacio latente, la reconstruccion de un ResNet-50 de ImageNet alcanza un 60,4 % de top-1 que sube al 67,4 % tras 10 pasos de refinamiento (original: 76,3 %), y una CNN pequena de CIFAR-10 alcanza el 66 % de precision de test en 2,8 veces menos pasos que Adam sobre sus pesos. No se dispone de informacion sobre el uso de RLHF, DPO u otras tecnicas de alineacion.

La exportacion de Xylolabs aplica cuantizacion post-entrenamiento con empaquetado en tiles para el formato Tensix, verificada en CPU (PyTorch 2.15.0) frente al checkpoint original: la variante bfp8 mantiene una PCC media de pesos de 0,999972 (minima 0,999932, rel-L2 media 0,00741) y la bfp4 una PCC media de 0,993502 (minima 0,988767, rel-L2 media 0,11337).

## Capacidades

- Codificacion de redes neuronales en un espacio latente compacto y diferenciable.
- Decodificacion y reconstruccion de pesos de redes neuronales a partir de latentes.
- Comparacion y agrupacion de modelos relacionados en el espacio latente.
- Optimizacion de pesos en el espacio latente (refinamiento iterativo de latentes).
- Aceleracion de la optimizacion de redes pequenas frente a Adam sobre los pesos (1,23x en Theta-1B, segun datos del modelo base).
- No soporta generacion de texto, codigo, matematicas, vision ni tool calling: no es un modelo de lenguaje.
- No dispone de modo thinking, audio ni capacidades multilingues.

## Casos de uso

- Reconstruccion y compresion de checkpoints: codificar los pesos de una red entrenada en el latente de Theta-1B permite almacenar una representacion compacta y decodificarla de vuelta, util para archivar o distribuir modelos con menor huella de almacenamiento.
- Refinamiento de pesos tras reconstruccion: aplicar pasos de refinamiento en el espacio latente para recuperar precision perdida en la reconstruccion (en el modelo base, el ResNet-18 de CIFAR-10 pasa de 82,0 % a 82,7 % top-1 tras 10 pasos).
- Optimizacion de redes pequenas: usar el latente como espacio de busqueda para ajustar pesos de CNNs o MLPs pequenos con menos pasos que la optimizacion directa con Adam (1,23x de aceleracion en Theta-1B).
- Analisis de similitud entre modelos: proyectar checkpoints en el latente para agrupar modelos relacionados y detectar duplicados o linajes de fine-tuning.
- Despliegue en aceleradores Tenstorrent: las variantes bfp8-packed y bfp4-packed estan empaquetadas en tiles Tensix listas para cargar en hardware Wormhole o Blackhole, con verificacion y desempaquetado mediante la herramienta `tensix-bfp-gptq`.
- Investigacion en aprendizaje en espacio de pesos: servir como punto de partida para experimentos de meta-aprendizaje, inicializacion de redes o destilacion en el espacio de pesos.
- Evaluacion de cuantizacion: comparar la fidelidad de bfp8 frente a bfp4 en un modelo de 1B con metricas de PCC y rel-L2 por subsistema.

## Benchmarks y rendimiento

Resultados del checkpoint base Theta-1B (reconstruccion y refinamiento en espacio latente, top-1 de precision):

| Red | Original | Theta-1B (reconstruccion) | Theta-1B (tras 10 pasos) |
|---|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3 % | 82,0 % | 82,7 % |
| ResNet-18, CIFAR-100 (no vista) | 69,6 % | 58,2 % | 65,9 % |
| ViT-S, CIFAR-10 (no vista) | 85,1 % | 64,1 % | 74,7 % |
| ResNet-18, ImageNet | 69,7 % | 45,8 % | 54,1 % |
| ResNet-50, ImageNet | 76,3 % | 35,8 % | 52,7 % |
| ViT-S, ImageNet | 79,4 % | 0,3 % | 0,6 % |
| Media | 77,7 % | 47,7 % | 55,1 % |
| GPT-2 (6 capas x 128), LM1B: perdida next-token | 4,75 | 7,55 | 6,21 |

Paridad de pesos de la exportacion cuantizada frente al checkpoint original (128 matrices):

| Carpeta | Tamano | Matrices | PCC minima | PCC media | rel-L2 media |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 1,11 GB | 128 | 0,999932 | 0,999972 | 0,00741 |
| bfp4-packed | 0,66 GB | 128 | 0,988767 | 0,993502 | 0,11337 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para bfp8-packed y 0,66 GB para bfp4-packed en pesos; el checkpoint sin cuantizar ronda los 2 GB en bf16.
- GPU recomendadas: el modelo base puede ejecutarse en cualquier GPU con al menos 2-4 GB de VRAM; las variantes tile-packed estan disenadas para aceleradores Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3060, RTX 4060 o superiores) para el modelo base; las variantes empaquetadas requieren el runtime de Tenstorrent o el desempaquetado previo con `tensix-bfp-gptq`.
- Opciones de despliegue: `tensix-bfp-gptq` para verificar y desempaquetar los tiles; PyTorch para el checkpoint base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Theta-1B (base) | 1B | no disponible | Autoencoder de espacio de pesos | MIT | Hugging Face |
| Theta-200M | 200M | no disponible | Autoencoder de espacio de pesos | MIT | Hugging Face |
| Theta-3B | 3B | no disponible | Autoencoder de espacio de pesos | MIT | Hugging Face |
| theta-1b-Tenstorrent-Tensix | 1B | no disponible | Exportacion cuantizada Tensix (bfp8/bfp4) | MIT | Hugging Face |

No se conocen otros modelos publicos de espacio de pesos comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; su uso esta restringido a tareas sobre pesos de redes neuronales.
- La reconstruccion de pesos es imperfecta: la media de top-1 tras reconstruccion es del 47,7 % frente al 77,7 % original, y en arquitecturas como ViT-S de ImageNet la fidelidad es practicamente nula (0,3 %).
- La variante bfp4 introduce un error relativo L2 medio de 0,11337, notablemente mayor que bfp8 (0,00741); puede degradar la funcionalidad de los pesos reconstruidos.
- Los datos de idiomas y contexto no estan disponibles; no aplica el uso multilingue.
- Licencia MIT: permite uso comercial, pero se recomienda revisar el archivo NOTICE para conocer la revision de origen y las modificaciones de la exportacion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo no ha sido alineado con tecnicas de RLHF/DPO; no hay garantias de comportamiento en escenarios de produccion no relacionados con pesos.
- La exportacion solo cubre las 128 matrices lineales del transformer; las capas AdaLN, proyecciones de E/S, sampler y LAPE permanecen sin cuantizar y deben cargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/theta-1b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-1b
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Theta: https://weightspacelabs.ai/theta/
- Articulo arXiv (2612.25075): https://arxiv.org/abs/2612.25075
- Codigo de Theta: https://github.com/weightspacelabs/theta
- Quickstart: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Otros articulos referenciados en los tags: arxiv:2406.09997, arxiv:2603.23408, arxiv:2510.02096, arxiv:2607.03551, arxiv:2409.04434, arxiv:2303.04143, arxiv:2603.10090

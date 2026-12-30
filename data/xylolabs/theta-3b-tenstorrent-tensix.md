# Xylolabs/theta-3b-Tenstorrent-Tensix

## Resumen
Theta-3B-Tenstorrent-Tensix es una exportación cuantizada en formato tile-packed para hardware Tenstorrent Tensix del checkpoint weightspacelabs/theta-3b, un autoencoder transformer de 3B parámetros que opera en el espacio de pesos (weight space): codifica matrices de pesos de redes neuronales en un espacio latente compacto y diferenciable, y las decodifica de vuelta a redes funcionales. Lo desarrolla Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El aporte concreto de esta variante es ofrecer los pesos de las 112 matrices lineales del encoder y decoder transformer empaquetados en `bfloat8_b` (carpeta `bfp8-packed/`, 3,75 GB) y `bfloat4_b` (carpeta `bfp4-packed/`, 2,17 GB), listos para el formato de bloques de coma flotante de Tensix, manteniendo sin cuantizar AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE de `preprocessing/`. La relevancia inmediata es práctica: permite desplegar el modelo sobre aceleradores Tenstorrent con paridad de pesos medida frente al checkpoint original, algo que no está disponible en el repositorio base.

El modelo está entrenado sobre 50.000 modelos open-weight extraídos de más de 3,2 millones de modelos de Hugging Face, y se publica bajo licencia MIT, igual que el modelo base. El repositorio ocupa 7,7 GB y no expone pipeline de Hugging Face ni lista de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder de espacio de pesos (112 matrices lineales de encoder y decoder); sin datos adicionales de arquitectura (no disponible) |
| Parametros totales | 3B (modelo base weightspacelabs/theta-3b) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8, 3,75 GB) y bfloat4_b (BFP4 ~4,5 bits, 2,17 GB), tile-packed para Tensix; exportación en BF16 tras desempaquetar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors tile-packed en `bfp8-packed/` y `bfp4-packed/`, con tabla LAPE compartida en `preprocessing/lape.safetensors` |

## Arquitectura y entrenamiento
El modelo base es un transformer autoencoder de espacio de pesos de 3B parámetros: un encoder transforma las matrices de pesos de una red neuronal en un latente compacto y el decoder las reconstruye. Esta exportación cuantiza exclusivamente las 112 matrices lineales de encoder y decoder, dejando sin cuantizar AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE. El empaquetado usa el formato `bfloat8_b`/`bfloat4_b` de Tensix y el pipeline de verificación y desempaquetado se distribuye en `tensix-bfp-gptq`, con la validación `python -m tensix_bfp.packed verify` sobre `model/`.

Según la model card del modelo base, Theta se entrenó con 50.000 modelos open-weight seleccionados de más de 3,2 millones disponibles en Hugging Face, con el objetivo exclusivo de reconstruir pesos. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otro ajuste posterior. La paridad de pesos frente al checkpoint original se midió en CPU con PyTorch 2.15.0: BFP8 alcanza un mínimo de PCC de pesos de 0,999933, media de 0,999970 y error L2 relativo medio de 0,00763; BFP4 alcanza mínimo 0,988268, media 0,993310 y L2 relativo medio 0,11491.

## Capacidades
- Reconstrucción de redes neuronales: decodifica latentes en pesos funcionales, con precisión top-1 media del 55,0% en 6 redes tras reconstrucción directa y del 65,3% tras 10 pasos de refinamiento (originales: 77,7%).
- Optimización en espacio latente: 1,46× menos pasos que Adam sobre pesos para alcanzar la misma precisión de test, media geométrica sobre un CNN de CIFAR-10, un ViT pequeño y un MLP de Higgs.
- Refinamiento iterativo: pasos adicionales sobre el latente mejoran la precisión de la red decodificada (por ejemplo, ViT-S en CIFAR-10 pasa del 73,3% al 81,8% en Theta-3B).
- Agrupamiento semántico en espacio latente: modelos relacionados quedan próximos entre sí, lo que habilita búsqueda, comparación y análisis de checkpoints.
- Exportación a hardware: pesos empaquetados listos para bloques `bfloat8_b` y `bfloat4_b` de Tensix, con desempaquetado a BF16 para verificación en CPU.
- Tool calling, function calling, agentes y capacidades multilingües: no disponibles; el modelo no es un modelo de lenguaje generativo de texto.

## Casos de uso
- Compresión y archivo de checkpoints: codificar miles de matrices lineales de modelos abiertos en latentes compactos para almacenarlos y compararlos sin conservar los pesos completos; el encoder está entrenado sobre 50.000 modelos, lo que cubre arquitecturas habituales.
- Evaluación de similitud entre modelos: usar las distancias en el espacio latente para detectar derivados, merges o duplicados en un repositorio de checkpoints, ya que modelos relacionados se agrupan en el latente.
- Destilación y co-diseño de redes: decodificar latentes intermedios para obtener redes candidatas y filtrarlas por precisión antes de entrenar; Theta-3B llega al 52,3% en ResNet-18/ImageNet y al 62,4% tras 10 pasos de refinamiento, frente al 69,7% original.
- Optimización de pesos más rápida que Adam: aplicar descenso en el latente en lugar de actualizar cada parámetro, con 1,46× menos pasos sobre un CNN de CIFAR-10, un ViT pequeño y un MLP de Higgs; reduce el coste de experimentos de ajuste.
- Prototipado sobre aceleradores Tenstorrent: desplegar la variante BFP8 (3,75 GB) o BFP4 (2,17 GB) en placas Wormhole o Blackhole usando los formatos nativos de bloque flotante de Tensix y verificar la paridad con `tensix_bfp.packed verify`.
- Análisis y edición de redes con el latente como interfaz: interpolar, perturbar o proyectar latentes y volver a decodificar para estudiar la sensibilidad de una red a cambios en subespacios de pesos, con las matrices I/O, AdaLN y sampler conservadas en precisión alta.
- Investigación en weight-space learning: reproducir los resultados del paper con el código público `weightspacelabs/theta` y el notebook de quickstart, partiendo de los pesos cuantizados para experimentos con menor huella de memoria.

## Benchmarks y rendimiento

Reconstrucción de redes desde latentes (top-1, antes → después de 10 pasos de refinamiento), datos del modelo base:

| Red | Original | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 79,0 → 80,6% | 82,0 → 82,7% | 83,0 → 84,4% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 59,1 → 63,2% | 58,2 → 65,9% | 60,3 → 65,4% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 39,2 → 60,9% | 64,1 → 74,7% | 73,3 → 81,8% |
| ResNet-18, ImageNet | 69,7% | 34,0 → 42,6% | 45,8 → 54,1% | 52,3 → 62,4% |
| ResNet-50, ImageNet | 76,3% | 16,2 → 19,9% | (truncado en la model card) | (truncado en la model card) |

Resumen agregado y velocidad de optimización latente:

| Modelo | Reconstrucción, top-1 | Tras 10 pasos, top-1 | Aceleración sobre Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33× |
| Theta-1B | 47,7% | 55,1% | 1,23× |
| Theta-3B | 55,0% | 65,3% | 1,46× |

Paridad de la cuantización Tensix frente al checkpoint upstream (112 matrices, medido en CPU con PyTorch 2.15.0):

| Carpeta | Tamaño | Matrices | PCC mínimo de pesos | PCC medio de pesos | L2 relativo medio |
|---|---:|---:|---:|---:|---:|
| BFP8 `bfp8-packed/` | 3,75 GB | 112 | 0,999933 | 0,999970 | 0,00763 |
| BFP4 `bfp4-packed/` | 2,17 GB | 112 | 0,988268 | 0,993310 | 0,11491 |

No hay benchmarks de MMLU, HumanEval ni GSM8K: el modelo no es un LLM y no se han publicado resultados de ese tipo en la información disponible.

## Requisitos de hardware
- VRAM en hardware Tensix: BFP8 ocupa 3,75 GB y BFP4 2,17 GB para las 112 matrices empaquetadas; el repositorio completo suma 7,7 GB porque incluye ambas carpetas y la tabla LAPE.
- Memoria tras desempaquetar a BF16: no disponible en la información proporcionada; para 3B parámetros en BF16 el orden de magnitud esperado ronda los 6-7 GB, pero no está declarado por el autor.
- GPU: el modelo no está pensado para GPU; la verificación se hace en CPU. GPU recomendadas: no disponible.
- GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 ni similares.
- Opciones de despliegue: carga sobre Tenstorrent Tensix (Wormhole/Blackhole) con los formatos `bfloat8_b` y `bfloat4_b`; verificación y desempaquetado en CPU con `tensix-bfp-gptq` (comandos `python -m tensix_bfp.packed verify` y `unpack`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Formato para hardware Tensix | Reconstrucción media (top-1) | Refinamiento 10 pasos |
|---|---|---:|---|---|---:|---:|
| Theta-3B-Tenstorrent-Tensix | 3B | Autoencoder de espacio de pesos | MIT | Sí (BFP8/BFP4) | 55,0% | 65,3% |
| weightspacelabs/theta-3b | 3B | Autoencoder de espacio de pesos | MIT | No | 55,0% | 65,3% |
| weightspacelabs/theta-1B | 1B | Autoencoder de espacio de pesos | MIT | No | 47,7% | 55,1% |
| weightspacelabs/theta-200M | 200M | Autoencoder de espacio de pesos | MIT | No | 37,9% | 44,6% |

La diferencia de esta exportación frente al checkpoint base es el formato de pesos y su paridad medida (PCC mínimo 0,9999 en BFP8), no la calidad del modelo; el resto de comparables de la misma familia no declara versiones para Tensix.

## Limitaciones y advertencias
- Sesgos: no disponibles a nivel de contenido, al no ser un modelo de lenguaje; el sesgo relevante está en la colección de entrenamiento de 50.000 modelos extraídos de Hugging Face, sin análisis declarado de composición.
- Riesgo de reconstrucción imperfecta: las redes decodificadas pierden precisión (Theta-3B cae al 52,3% en ResNet-18/ImageNet frente al 69,7% original; en ResNet-50/ImageNet baja al 16,2% en Theta-200M y el dato de Theta-1B y Theta-3B aparece truncado en la model card). No debe asumirse fidelidad funcional completa sin evaluar con 10 pasos de refinamiento.
- Cuantización BFP4: PCC mínimo de pesos de 0,988268 y L2 relativo medio de 0,11491, sensiblemente peor que BFP8 (0,00763). BFP4 debe validarse por tarea antes de usarse en producción.
- Componentes no cuantizados: AdaLN, proyecciones de E/S, capas del sampler y `preprocessing/lape.safetensors` quedan fuera de la cuantización; omitir la tabla LAPE al descargar rompe la carga.
- Contexto e idiomas: no disponibles; no hay ventana de contexto declarada ni capacidades lingüísticas.
- Licencia: MIT, compatible con uso comercial, igual que el modelo base; se recomienda revisar NOTICE para la revisión de origen y las modificaciones.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Gobernanza: el repositorio tiene 65 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face; la reproducibilidad depende de `tensix-bfp-gptq` y PyTorch 2.15.0.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/theta-3b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-3b (revisión 9b4d99992ce291f616db9218e8b4ba546d3dd9f2)
- Herramienta de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/theta-3b-tenstorrent-tensix/
- Artículo de presentación de Theta: https://weightspacelabs.ai/theta/
- Paper (arXiv): https://arxiv.org/abs/2612.25075
- Código del modelo base: https://github.com/weightspacelabs/theta
- Notebook de inicio rápido: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Otros modelos de la familia: https://huggingface.co/weightspacelabs/theta-1B y https://huggingface.co/weightspacelabs/theta-200M
- Referencias adicionales citadas en las etiquetas (no descritas en la información disponible): arXiv 2406.09997, arXiv 2603.23408, arXiv 2510.02096, arXiv 2607.03551, arXiv 2409.04434, arXiv 2303.04143, arXiv 2603.10090

# Xylolabs/theta-200m-Tenstorrent-Tensix

## Resumen

`Xylolabs/theta-200m-Tenstorrent-Tensix` es una exportación cuantizada para hardware Tenstorrent Tensix del modelo base `weightspacelabs/theta-200m`, un autoencoder transformer de 200 millones de parámetros que opera en el espacio de pesos: codifica los pesos de una red neuronal en un espacio latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales. No es un modelo de lenguaje generativo al uso, sino un modelo de "weight-space learning" entrenado para reconstruir pesos de otras redes.

El repositorio no contiene un checkpoint en formato convencional, sino dos exportaciones "tile-packed" adaptadas a la representación numérica nativa de Tensix: `bfp8-packed/` (0,27 GB, 64 matrices transformer empaquetadas) y `bfp4-packed/` (0,17 GB, 4,5 bits efectivos). AdaLN, proyecciones de E/S, capas del sampler y la tabla `preprocessing/lape.safetensors` permanecen sin cuantizar. El modelo base fue entrenado sobre 50.000 modelos open-weight curados de más de 3,2 millones disponibles en Hugging Face.

Su relevancia es doble: por un lado, demuestra una ruta de despliegue de modelos de espacio de pesos en aceleradores Tenstorrent (Blackhole/Wormhole) mediante formatos `bfloat8_b` y `bfloat4_b`; por otro, valida que la cuantización tile-packed de Xylolabs preserva la fidelidad de pesos con PCC medio de 0,999973 en bfp8 y 0,993694 en bfp4. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder de espacio de pesos (64 matrices lineales de transformer, encoder y decoder) |
| Parametros totales | 200M (modelo base `weightspacelabs/theta-200m`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed), tile-packed para Tensix; pesos no cuantizados en AdaLN, E/S, sampler y LAPE |
| Idiomas soportados | No disponible (modelo de espacio de pesos, no de texto) |
| Licencia | MIT |
| Formato de pesos | Safetensors tile-packed (`bfp8-packed/`, `bfp4-packed/`) + `preprocessing/lape.safetensors` |
| Tamano del repo | 2,2 GB |
| Modelo base | `weightspacelabs/theta-200m` (revision `f7e7f518f777`) |
| Revision de cuantizacion | Xylolabs tensix-bfp-gptq |

## Arquitectura y entrenamiento

Theta-200M es un transformer de 200 millones de parámetros que actúa como autoencoder sobre pesos de redes neuronales: un encoder transforma el conjunto de pesos de una red en un latente compacto y diferenciable, y un decoder lo reconstruye en pesos funcionales. El checkpoint cuantizado cubre las 64 matrices lineales de transformer del encoder y del decoder; el resto de componentes (AdaLN, proyecciones de entrada/salida, capas del sampler y la tabla LAPE de preprocesado) se mantienen en precisión original.

El modelo base se entrenó sobre 50.000 modelos open-weight seleccionados de más de 3,2 millones de repositorios de Hugging Face. La cuantización de Xylolabs aplica GPTQ en el espacio de pesos con empaquetado en tiles compatibles con Tensix (`bfloat8_b` y `bfloat4_b`), y publica métricas de paridad frente al checkpoint upstream medidas en CPU con PyTorch 2.15.0: PCC mínimo de 0,999966 y PCC medio de 0,999973 para bfp8 (rel-L2 medio 0,00728); PCC mínimo de 0,991989 y PCC medio de 0,993694 para bfp4 (rel-L2 medio 0,11205).

## Capacidades

- Codificacion de pesos de redes neuronales en un latente compacto y diferenciable.
- Decodificacion del latente de vuelta a pesos funcionales de la red original.
- Reconstruccion de redes con precisión razonable: en el modelo base Theta-200M, top-1 medio de 37,9% tras reconstruccion y 44,6% tras 10 pasos de refinamiento (originales: 77,7%).
- Optimizacion en espacio latente: 1,33× menos pasos que Adam sobre los pesos en el benchmark del modelo base.
- Comparacion y agrupamiento de modelos por similitud en el espacio latente.
- Exportacion tile-packed especifica para Tenstorrent Tensix en dos precisiones (bfp8 y bfp4).
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues: es un modelo de espacio de pesos, no un LLM.

## Casos de uso

- Compresion de checkpoints para despliegue en Tenstorrent: usar `bfp8-packed/` o `bfp4-packed/` para reducir el peso de un modelo de 200M a 0,27 GB o 0,17 GB respectivamente, manteniendo paridad de pesos verificada (PCC medio > 0,99) antes de cargarlo en Blackhole o Wormhole.
- Investigacion en weight-space learning: emplear el encoder para mapear pesos de redes pequenas (ResNet-18, ViT-S, MLPs) a un latente y estudiar similitudes, interpolaciones o clustering entre arquitecturas.
- Refinamiento de redes decodificadas: partir de un latente, decodificar pesos y aplicar unos pasos de refinamiento en el latente para recuperar precision (en el modelo base, ResNet-18 CIFAR-10 pasa de 79,0% a 80,6% tras 10 pasos).
- Optimizacion de pesos en espacio latente: sustituir parte del entrenamiento clasico por optimizacion sobre el latente, con speedups reportados de 1,33× frente a Adam en el modelo base.
- Pipeline de cuantizacion reproducible: usar `tensix-bfp-gptq` para verificar y desempaquetar los tiles (`python -m tensix_bfp.packed verify` y `unpack`) e integrarlo en un flujo de CI que valide paridad de pesos antes de publicar.
- Evaluacion comparativa de formatos Tensix: medir el impacto de bfp8 frente a bfp4 en tareas downstream concretas (clasificacion de imagenes, perdida de next-token en GPT-2) usando el mismo modelo base como referencia.

## Benchmarks y rendimiento

Paridad de pesos del checkpoint cuantizado frente al modelo base (medida en CPU, PyTorch 2.15.0, 64 matrices transformer):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 0,27 GB | 64 | 0,999966 | 0,999973 | 0,00728 |
| `bfp4-packed/` | 0,17 GB | 64 | 0,991989 | 0,993694 | 0,11205 |

Rendimiento del modelo base Theta-200M (referencia, no del checkpoint cuantizado):

| Metrica | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|
| Top-1 medio tras reconstruccion | 37,9% | 47,7% | 55,0% |
| Top-1 medio tras 10 pasos de refinamiento | 44,6% | 55,1% | 65,3% |
| Speedup de optimizacion latente vs Adam | 1,33× | 1,23× | 1,46× |

Por red (Theta-200M, reconstruccion → refinamiento): ResNet-18 CIFAR-10 79,0 → 80,6% (original 86,3%); ResNet-18 CIFAR-100 59,1 → 63,2% (original 69,6%); ViT-S CIFAR-10 39,2 → 60,9% (original 85,1%); ResNet-18 ImageNet 34,0 → 42,6% (original 69,7%); ResNet-50 ImageNet 16,2 → 19,9% (original 76,3%); GPT-2 LM1B next-token loss 7,69 → 6,28 (original 4,75). No se han publicado resultados de benchmarks de tareas downstream específicos para las versiones tile-packed más allá de la paridad de pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el checkpoint tile-packed (requiere runtime Tensix, no CUDA). El modelo base de 200M en fp16 ocupa aproximadamente 400 MB de pesos; en bfp8-packed el repo pesa 0,27 GB y en bfp4-packed 0,17 GB.
- GPU recomendadas: no aplica para la version Tensix; el modelo base puede ejecutarse en cualquier GPU consumer con al menos 2-4 GB de VRAM efectiva.
- Cabe en GPU consumer: el modelo base si (RTX 3060, RTX 4060 o superiores); las versiones tile-packed requieren hardware Tenstorrent Tensix (Blackhole, Wormhole) o desempaquetado previo a un formato estandar.
- Opciones de despliegue: `tensix-bfp-gptq` para verificar y desempaquetar; el modelo base es compatible con PyTorch. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (recon. top-1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Xylolabs/theta-200m-Tenstorrent-Tensix` (bfp8) | 200M | No aplica | Paridad de pesos PCC 0,999973 | MIT | Hugging Face |
| `Xylolabs/theta-200m-Tenstorrent-Tensix` (bfp4) | 200M | No aplica | Paridad de pesos PCC 0,993694 | MIT | Hugging Face |
| `weightspacelabs/theta-200m` | 200M | No aplica | 37,9% / 44,6% (10 pasos) | MIT | Hugging Face |
| `weightspacelabs/theta-1B` | 1B | No aplica | 47,7% / 55,1% | MIT | Hugging Face |
| `weightspacelabs/theta-3B` | 3B | No aplica | 55,0% / 65,3% | MIT | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingues. Cualquier uso que asuma esas funciones es incorrecto.
- La cuantizacion bfp4 introduce una perdida notable de fidelidad (rel-L2 medio 0,112 frente a 0,00728 en bfp8); para tareas sensibles a la precision de pesos, preferir bfp8.
- Las metricas de reconstruccion del modelo base son bajas en redes de mayor escala (ResNet-50 ImageNet 16,2% → 19,9% en Theta-200M); no esperar reconstruccion fiel de modelos grandes con este tamano.
- Requiere hardware Tenstorrent Tensix o desempaquetado previo con `tensix-bfp-gptq`; no es un checkpoint directamente consumible por runtimes CUDA estandar.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia MIT heredada del modelo base; verificar el archivo NOTICE para la revision de origen y las modificaciones aplicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria sobre estas exportaciones concretas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/theta-200m-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-200m/tree/f7e7f518f777035b8cb0dedf835603145c3caedf
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Theta: https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release
- Paper de Theta: https://arxiv.org/abs/2612.25075
- Codigo de Theta: https://github.com/weightspacelabs/theta
- Notebook de inicio rapido: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Checkpoints relacionados: https://huggingface.co/weightspacelabs/theta-200M, https://huggingface.co/weightspacelabs/theta-1B, https://huggingface.co/weightspacelabs/theta-3B
- Referencias adicionales citadas en tags: arxiv:2406.09997, arxiv:2603.23408, arxiv:2510.02096, arxiv:2607.03551, arxiv:2409.04434, arxiv:2303.04143, arxiv:2603.10090

# weightspacelabs/theta-1B

## Resumen

Theta-1B es el checkpoint de 1.000 millones de parametros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no procesa texto ni imagenes: aprende de las propias redes neuronales, codificando y decodificando sus pesos en un espacio latente compacto y diferenciable. El modelo permite comprimir un conjunto de pesos en un vector latente, comparar redes entre si, reconstruirlas y optimizarlas directamente en ese espacio.

El modelo forma parte de una familia de tres checkpoints (200M, 1B y 3B). El mayor, Theta-3B, es un transformer de 3.000 millones de parametros entrenado sobre 50.000 modelos de pesos abiertos, curados a partir de mas de 3,2 millones de modelos alojados en Hugging Face. La version 1B aqui descrita ocupa un punto intermedio de la familia y esta publicada bajo licencia MIT.

La relevancia de Theta radica en que abre una via distinta al entrenamiento tradicional: en lugar de ajustar pesos con descenso de gradiente clasico, permite optimizar en el espacio latente aprendido. En tareas como un CNN de CIFAR-10, la optimizacion latente alcanza la misma precision de test con menos pasos que Adam sobre los pesos, y la reconstruccion de redes no vistas conserva buena parte de su rendimiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fundacional de pesos, encoder-decoder de espacio latente) |
| Parametros totales | 1B (1.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre tensores de pesos, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Theta es un transformer entrenado para reconstruir pesos de redes neuronales. El pipeline codifica los parametros de una red de entrada en un latente compacto y posteriormente los decodifica de vuelta a un conjunto de pesos funcional. El checkpoint 1B forma parte de una familia escalada (200M, 1B, 3B) en la que el modelo mayor se entreno sobre 50.000 modelos de pesos abiertos, seleccionados de un corpus de mas de 3,2 millones de modelos de Hugging Face.

El entrenamiento se centra exclusivamente en la reconstruccion de pesos, sin RLHF ni DPO, ya que no es un modelo generativo de texto. La innovacion principal es el propio espacio latente de pesos: un espacio diferenciable donde redes relacionadas quedan proximas entre si, lo que habilita comparacion, reconstruccion y optimizacion directa. El modelo se distribuye a traves del paquete `wsl-theta` con una clase `WeightSpacePipeline` que expone las operaciones de encoding, decoding, conditioning y guardado.

## Capacidades

- Codificacion de pesos de redes neuronales en un latente compacto y diferenciable.
- Decodificacion de latentes de vuelta a redes funcionales.
- Reconstruccion de redes no vistas durante el entrenamiento (evaluado en ResNet-18, ResNet-50, ViT-S y un GPT-2 pequeno).
- Refinamiento latente: mejora de la precision tras pasos adicionales de optimizacion en el espacio latente.
- Optimizacion en espacio de pesos: reduccion del numero de pasos necesarios para alcanzar una precision objetivo frente a Adam.
- Agrupacion semantica: modelos relacionados caen cerca en el espacio latente.
- Condicionamiento y guardado de pipelines mediante la API de `wsl-theta`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstruccion y compresion de checkpoints: codificar los pesos de una red entrenada en un latente compacto y decodificarlos despues, util para almacenar o transportar modelos de forma mas eficiente y para estudiar cuanto rendimiento se conserva.
- Optimizacion acelerada de redes pequenas y medianas: usar la optimizacion latente para reducir el numero de pasos hasta una precision objetivo en tareas como un CNN de CIFAR-10, donde la familia Theta reporta aceleraciones de hasta 2,8x frente a Adam con la restriccion de shell.
- Busqueda y comparacion de modelos: aprovechar que redes relacionadas se agrupan en el espacio latente para tareas de recuperacion, deduplicacion o analisis de similitud entre checkpoints de un model zoo.
- Inicializacion y refinamiento: partir de un latente decodificado y aplicar pasos de refinamiento para acercar una red reconstruida a su rendimiento original, util en pipelines de destilacion o adaptacion.
- Investigacion en weight space learning: usar el checkpoint como baseline o componente en experimentos de aprendizaje en espacio de pesos, comparando con SANE, GeoSANE, HuggingSANE, WeightCLIP o NiNo.
- Analisis de robustez y procedencia de modelos: estudiar como se distribuyen distintas familias de redes (CNN, ViT, MLP) en el espacio latente para detectar relaciones o anomalias entre checkpoints.
- Prototipado educativo: explorar de forma practica las ideas de weight space learning mediante el notebook de quickstart y el paquete `wsl-theta`.

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint 1B, junto con el resto de la familia. La reconstruccion se mide como precision top-1 media de 6 redes decodificadas desde los latentes (originales: 77,7%), antes y despues de 10 pasos de refinamiento latente.

| Metrica | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|
| Reconstruccion, top-1 | 37,9% | 47,7% | 55,0% |
| Tras 10 pasos de refinamiento, top-1 | 44,6% | 55,1% | 65,3% |
| Aceleracion de optimizacion latente sobre Adam | 1,33x | 1,23x | 1,46x |

Detalle por red (top-1 original → reconstruido → tras 10 pasos de refinamiento), para Theta-1B:

| Red | Original | Theta-1B |
|---|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 82,0 → 82,7% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 58,2 → 65,9% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 64,1 → 74,7% |
| ResNet-18, ImageNet | 69,7% | 45,8 → 54,1% |
| ResNet-50, ImageNet | 76,3% | 35,8 → 52,7% |
| ViT-S, ImageNet | 79,4% | 0,3 → 0,6% |
| GPT-2 (6 capas x 128), LM1B: perdida siguiente token | 4,75 | 7,55 → 6,21 |

Optimizacion latente por tarea (pasos hasta la misma precision de test, mediana de 10 semillas):

| Tarea | Adam | Theta-1B |
|---|---:|---:|
| CNN CIFAR-10 (66% test) | 7.934 | 5.037 (1,58x) |
| Tiny ViT, CIFAR-10 | 3.060 | 3.150 (0,97x) |
| Higgs MLP | 1.730 | 1.430 (1,21x) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,5 GB en safetensors, por lo que la inferencia en precision completa requiere del orden de 6-8 GB de VRAM contando overhead; no se publican cifras oficiales de cuantizacion.
- GPU recomendadas: una GPU con al menos 8-12 GB de VRAM para el checkpoint 1B en precision completa; A100 o H100 para lotes grandes o para el checkpoint 3B.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060/4060 de 8 GB, RTX 4070/4080, RTX 4090). Para el checkpoint 3B se recomienda 16 GB o mas.
- Opciones de despliegue: el modelo se usa mediante el paquete `wsl-theta` (`WeightSpacePipeline.from_pretrained(...).to("cuda")`), sobre PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Theta-1B se compara con los otros checkpoints de su propia familia y con enfoques de weight space learning de la literatura. No se dispone de tablas de parametros, contexto y licencia homogeneas para SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo o GHN-3 en la informacion proporcionada.

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Theta-200M | 200M | Fundacional de pesos | MIT | Hugging Face |
| Theta-1B | 1B | Fundacional de pesos | MIT | Hugging Face |
| Theta-3B | 3B | Fundacional de pesos | MIT | Hugging Face |
| SANE / GeoSANE / HuggingSANE | No disponible | Weight space learning | No disponible | Papers |
| NiNo / GHN-3 | No disponible | Weight space learning | No disponible | Papers |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- La reconstruccion no es perfecta: en el checkpoint 1B la precision media top-1 cae de 77,7% a 47,7% antes de refinamiento y a 55,1% tras 10 pasos. Redes grandes como ViT-S en ImageNet se reconstruyen muy deficientemente (0,3% → 0,6%).
- El rendimiento depende de la red: las arquitecturas cercanas a las vistas en entrenamiento se reconstruyen mejor que las lejanas; conviene validar en la red concreta antes de usarlo en produccion.
- La aceleracion de optimizacion latente no es universal: en el Tiny ViT de CIFAR-10 el checkpoint 1B es ligeramente mas lento que Adam (0,97x).
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre modelos de Hugging Face puede heredar sesgos de la distribucion de checkpoints de ese corpus.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo analogo es producir pesos decodificados que no reproducen fielmente el comportamiento de la red original.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; conviene revisar la licencia del codigo (`wsl-theta`) y de los modelos de origen cuyos pesos se manipulen.
- Caveats de produccion: el ecosistema de despliegue es limitado (solo PyTorch y `wsl-theta`), sin soporte documentado para servidores de inferencia estandar; la documentacion de cuantizacion y latencia es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/weightspacelabs/theta-1B
- Checkpoint 200M: https://huggingface.co/weightspacelabs/theta-200M
- Checkpoint 3B: https://huggingface.co/weightspacelabs/theta-3B
- Blog: https://weightspacelabs.ai/theta/
- Codigo: https://github.com/weightspacelabs/theta
- Quickstart: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- SANE: https://arxiv.org/abs/2406.09997
- GeoSANE: https://arxiv.org/abs/2603.23408
- HuggingSANE: https://arxiv.org/abs/2510.02096
- WeightCLIP: https://arxiv.org/abs/2607.03551
- NiNo: https://arxiv.org/abs/2409.04434
- GHN-3: https://arxiv.org/abs/2303.04143
- Survey of Weight Space Learning: https://arxiv.org/abs/2603.10090
- Benchmarking en weight space learning: https://openreview.net/forum?id=r2QmG8OjJ9
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning

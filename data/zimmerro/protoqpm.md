# zimmerro/ProtoQPM

## Resumen

ProtoQPM es un clasificador de imagenes globalmente interpretable basado en prototipos, desarrollado por Robert Zimmermann, Thomas Norrenbrock y Bodo Rosenhahn (paper presentado en AAAI-27 y version extendida en arXiv:2612.18322). El modelo se construye sobre un backbone estrictamente congelado —principalmente DINOv2 ViT-B/14 con registers— y anade un pequeno adaptador MLP que proyecta cada token de parche a un espacio de caracteristicas donde se aprenden prototipos.

La innovacion clave es un programa cuadratico que selecciona un conjunto reducido de prototipos generales y asigna el mismo numero de ellos a cada clase, proyectando cada prototipo sobre un parche real de entrenamiento. Asi, una prediccion se puede leer como "esta es la clase A porque estas partes se parecen a estos parches de entrenamiento", y dos clases se pueden comparar mediante los prototipos que comparten.

El repositorio incluye checkpoints para seis backbones congelados (DINOv2 ViT-S/14, B/14 y L/14 con registers, DINOv3 ViT-B/16, SigLIP 2 B/16 e I-JEPA ViT-H/14), con presupuestos de 100 y 200 prototipos, y ocupa 9,3 GB. Su relevancia radica en ofrecer una alternativa de interpretabilidad global —no post-hoc— con precision competitiva en clasificacion de grano fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT congelado (DINOv2/DINOv3/SigLIP 2/I-JEPA) + adaptador MLP + capa de prototipos |
| Parametros totales | No disponible (el checkpoint DINOv2-B/14 parte de un ViT-B/14 de ~86M; el total exacto del adaptador y prototipos no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada basada en imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

ProtoQPM parte de un backbone de vision estrictamente congelado. Un adaptador MLP ligero transforma cada token de parche en un espacio de caracteristicas en el que se aprenden prototipos. A continuacion, un programa cuadratico selecciona un conjunto pequeno de prototipos generales y asigna el mismo numero de prototipos a cada clase (por ejemplo, 6 de cada uno en el presupuesto de 200). Cada prototipo se proyecta sobre un parche real de entrenamiento, lo que garantiza que las evidencias visuales de la prediccion sean reales y no abstracciones latentes.

El entrenamiento presenta dos etapas: una "projected" (modelos proyectados) y una "fine-tuned" (ajuste fino adicional). El repositorio publica resultados para ambas. El backbone no se modifica en ningun caso, de modo que la interpretabilidad no depende de reentrenar la red troncal. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO (no aplican a este tipo de modelo).

## Capacidades

- Clasificacion de imagenes de grano fino (aves, coches, perros, aeronaves).
- Clasificacion de imagenes de uso general (ImageNet-1k).
- Interpretabilidad global: cada prediccion se explica mediante un conjunto pequeno de prototipos asociados a parches reales de entrenamiento.
- Comparacion entre clases mediante los prototipos compartidos.
- Funciona sobre multiples backbones congelados (DINOv2 S/B/L, DINOv3, SigLIP 2, I-JEPA), lo que permite cambiar la troncal sin rediseñar el clasificador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto (es un modelo de vision puro).
- No se declara soporte multilingue (no aplica).

## Casos de uso

- Clasificacion biologica de especies: en aplicaciones de ciencia ciudadana o inventarios de fauna, el modelo identifica 200 especies de aves (CUB-200-2011) con 89,1 % de top-1 y permite que un experto revise que parches de la imagen justifican la prediccion, algo util cuando hay que auditar identificaciones.
- Inspeccion visual en industria automotriz: la clasificacion de Stanford Cars (91,1 % top-1) con evidencia por prototipos permite verificar si una prediccion se apoya en partes del vehiculo (faros, parrilla, carroceria), util en control de calidad y catalogacion.
- Analisis de imagen aerea: para clasificar variantes de aeronaves (FGVC-Aircraft, 81,5 %) con trazabilidad de que prototipos de entrenamiento respaldan la decision, adecuado en entornos donde se exige explicabilidad.
- Sistemas de recomendacion de imagenes de productos: el modelo puede clasificar articulos (por ejemplo, coches o animales de compañia) y justificar la etiqueta usada para segmentar el catalogo.
- Investigacion en interpretabilidad: el repositorio incluye 86 checkpoints de baselines (linear probe, etc.) con las mismas semillas, lo que permite replicar comparaciones controladas entre metodos interpretables y no interpretables.
- Despliegue en pipelines de analisis de imagenes con requisitos regulatorios: la licencia MIT y la naturaleza congelada del backbone facilitan integrar el modelo como modulo de clasificacion con informes de evidencia por parche.
- Evaluacion comparativa de backbones: al ofrecer seis backbones preentrenados, se puede elegir el equilibrio entre precision (DINOv3 ViT-B/16 en Stanford Cars: 93,3 %) y coste de inferencia (DINOv2 ViT-S/14).

## Benchmarks y rendimiento

Top-1 accuracy (%), media ± desviacion estandar sobre 5 semillas (3 en ImageNet-1k), recompilado de los archivos publicados. Datos declarados por el autor en el model-index:

| Modelo / backbone | Prototipos | Etapa | CUB-200-2011 | Stanford Cars | Stanford Dogs | FGVC-Aircraft | ImageNet-1k |
|---|---|---|---|---|---|---|---|
| DINOv2-B/14 | 100 (5/clase) | projected | 88,7 ± 0,5 | 90,3 ± 0,6 | 86,9 ± 0,1 | 81,0 ± 1,4 | 82,4 ± 0,1 |
| DINOv2-B/14 | 100 (5/clase) | fine-tuned | 89,1 ± 0,4 | 90,8 ± 0,7 | 87,1 ± 0,2 | 81,6 ± 1,1 | 83,1 ± 0,2 |
| DINOv2-B/14 | 200 (6/clase) | projected | 89,1 ± 0,2 | 91,1 ± 0,3 | 86,9 ± 0,4 | 81,5 ± 0,9 | 81,5 ± 0,3 |
| DINOv2-B/14 | 200 (6/clase) | fine-tuned | 89,5 ± 0,3 | 91,5 ± 0,2 | 87,6 ± 0,3 | 82,6 ± 0,8 | 83,4 ± 0,3 |
| DINOv2-S/14 | 200 (6/clase) | projected | 85,8 ± 0,3 | 84,4 ± 0,2 | 81,5 ± 0,1 | 75,2 ± 0,6 | no disponible |
| DINOv2-S/14 | 200 (6/clase) | fine-tuned | 86,4 ± 0,3 | 85,5 ± 0,2 | 82,4 ± 0,1 | 76,9 ± 0,6 | no disponible |
| DINOv2-L/14 | 200 (6/clase) | projected | 85,0 ± 0,3 | 89,6 ± 0,8 | 85,8 ± 0,4 | 81,7 ± 0,9 | no disponible |
| DINOv2-L/14 | 200 (6/clase) | fine-tuned | 85,5 ± 0,3 | 90,3 ± 0,7 | 86,9 ± 0,2 | 83,1 ± 0,9 | no disponible |
| DINOv3 ViT-B/16 | 200 (6/clase) | projected | 88,3 ± 0,2 | 93,3 ± 0,1 | 87,4 ± 0,2 | 87,0 ± 0,6 | no disponible |
| DINOv3 ViT-B/16 | 200 (6/clase) | fine-tuned | 88,5 ± 0,2 | 93,4 ± 0,1 | 87,7 ± 0,1 | 87,4 ± 0,6 | no disponible |
| SigLIP 2 B/16 | 200 (6/clase) | projected | 78,8 ± 0,4 | 93,5 ± 0,3 | 81,0 ± 0,3 | 80,5 ± 0,6 | no disponible |
| SigLIP 2 B/16 | 200 (6/clase) | fine-tuned | 79,6 ± 0,3 | 93,8 ± 0,2 | 81,9 ± 0,2 | 82,0 ± 0,3 | no disponible |
| I-JEPA ViT-H/14 | 200 (6/clase) | projected | 60,8 ± 0,9 | 38,9 ± 0,9 | 79,2 ± 0,3 | 56,6 ± 1,8 | no disponible |
| I-JEPA ViT-H/14 | 200 (6/clase) | fine-tuned | 62,6 ± 0,6 | 43,2 ± 1,0 | 79,6 ± 0,2 | 60,5 ± 1,2 | no disponible |

CUB uncropped (DINOv2-B/14, 200 prototipos, 6/clase): projected 85,8 ± 0,2; fine-tuned 86,5 ± 0,3. Nota del autor: los modelos `cub` se entrenaron con imagenes recortadas a las cajas delimitadoras; el codigo publico recorta las imagenes al cargarlas, lo que produce diferencias minimas en las puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 9,3 GB e incluye 6 backbones con multiples presupuestos y baselines, no un unico checkpoint. Un ViT-B/14 en fp16 requiere del orden de 0,2-0,5 GB de pesos, pero el dato exacto no se declara.
- GPU recomendadas: no disponible (no se indica en la informacion). Por tamano de backbone, DINOv2 ViT-B/14 cabe en GPU consumer de gama alta como RTX 4090; ViT-L/14 y ViT-H/14 (I-JEPA) requieren mas memoria.
- Cabe en GPU consumer: si para ViT-S/14 y ViT-B/14; ViT-L/14 y ViT-H/14 probablemente requieren GPU de datacenter (A100/H100), aunque el autor no lo especifica.
- Opciones de despliegue: libreria pytorch (se puede exportar a TorchScript/ONNX, no declarado); soporte en vLLM/llama.cpp/Ollama/TGI no disponible (es un modelo de vision, no de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendi. (DINOv2-B/14) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtoQPM (DINOv2-B/14, 200 prot.) | Backbone ViT-B/14 + adaptador + prototipos | Imagen | 89,1-89,5 CUB; 91,1-91,5 Cars; 86,9-87,6 Dogs; 81,5-82,6 Aircraft; 81,5-83,4 ImageNet | MIT | Hugging Face (zimmerro/ProtoQPM) |
| Linear probe (baseline del repo) | Backbone ViT-B/14 + cabeza lineal | Imagen | 89,7 CUB; 91,3 Cars; 86,9 Dogs; 72,0 Aircraft; 81,1 ImageNet | MIT (mismo repo) | Hugging Face (carpeta baselines/) |
| Backbones originales (DINOv2/DINOv3/SigLIP 2/I-JEPA) | Variados | Imagen | No comparable directamente sin clasificador | Propias de cada backbone | Repositorios oficiales |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el modelo hereda los sesgos de los backbones congelados (DINOv2, DINOv3, SigLIP 2, I-JEPA).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero una clasificacion erronea puede venir acompanada de prototipos que parezcan plausibles; la evidencia por parches debe interpretarse con cautela.
- Limitaciones de contexto o idioma: no es un modelo de texto; no soporta lenguaje natural ni contexto conversacional.
- Restricciones de licencia: MIT, permite uso comercial; sin embargo, los backbones subyacentes tienen sus propias licencias (DINOv2/DINOv3 de Meta, SigLIP 2 de Google, I-JEPA de Meta) que conviene revisar antes de distribuir.
- Caveats para produccion: la precision de I-JEPA ViT-H/14 es muy inferior (60,8 % CUB, 38,9 % Cars), por lo que no es recomendable para clasificacion de grano fino. Los modelos `cub` dependen del recorte por cajas delimitadoras y el codigo publico obtiene diferencias minimas. No hay resultados oficiales verificados (`verified: false` en el model-index).
- El modelo no es de proposito general: solo clasifica las clases para las que se entreno cada checkpoint (200 aves, 196 coches, 120 perros, 100 aeronaves, 1000 clases de ImageNet).

## Enlaces

- Hugging Face: https://huggingface.co/zimmerro/ProtoQPM
- Paper (arXiv): https://arxiv.org/abs/2612.18322
- Codigo: https://github.com/RobertZimm/ProtoQPM
- Backbone base: https://huggingface.co/facebook/dinov2-with-registers-base

# zimmerro/ProtoQPM

## Resumen

ProtoQPM es un clasificador de imágenes globalmente interpretable basado en prototipos, desarrollado por Robert Zimmermann, Thomas Norrenbrock y Bodo Rosenhahn (paper presentado en AAAI-27 y disponible como arXiv:2612.18322). Se construye sobre un backbone ViT estrictamente congelado (por defecto `facebook/dinov2-with-registers-base`) al que se añade un pequeño adaptador MLP que proyecta cada token de parche a un espacio de características donde se aprenden prototipos. Un programa cuadrático selecciona un conjunto reducido de prototipos generales, asigna el mismo número de ellos a cada clase y proyecta cada prototipo sobre un parche real de entrenamiento, de modo que una predicción se puede leer como "esta imagen es de la clase A porque estas partes se parecen a estos parches de entrenamiento".

El repositorio publica checkpoints para seis backbones congelados: DINOv2 ViT-S/14, ViT-B/14 y ViT-L/14 (todos con registers), DINOv3 ViT-B/16, SigLIP 2 B/16 e I-JEPA ViT-H/14. El tamaño del repo (9,3 GB) refleja el conjunto completo de checkpoints, no un único modelo. Es relevante para investigación en explainable AI aplicada a clasificación de grano fino (CUB-200-2011, Stanford Cars, Stanford Dogs, FGVC-Aircraft), donde la interpretabilidad global por prototipos compartidos entre clases permite comparar dos clases a través de los prototipos que comparten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT congelado (DINOv2/DINOv3/SigLIP 2/I-JEPA) + adaptador MLP + capa de prototipos con proyección a parches reales |
| Parametros totales | No disponible (depende del backbone; el repo de 9,3 GB agrupa seis backbones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada por parches de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

ProtoQPM mantiene el backbone completamente congelado y aprende únicamente un adaptador MLP que mapea cada token de parche a un espacio de características donde se optimizan los prototipos. Posteriormente, un programa cuadrático (QP) selecciona un subconjunto pequeño de prototipos generales y asigna exactamente el mismo número de prototipos a cada clase (5 por clase con presupuesto de 100 prototipos, 6 por clase con presupuesto de 200). Cada prototipo se proyecta sobre un parche real del conjunto de entrenamiento, lo que ancla la explicación a evidencia visual concreta. Se reportan dos etapas de checkpoint: "projected" (tras la proyección de prototipos) y "fine-tuned" (ajuste posterior), con ganancias típicas de 0,3 a 1,5 puntos de accuracy.

El entrenamiento se realiza sobre datasets de clasificación de grano fino (CUB-200-2011, Stanford Cars, Stanford Dogs, FGVC-Aircraft) e ImageNet-1k, con 5 semillas por configuración (3 en ImageNet-1k). La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se empleó RLHF/DPO (no aplica a clasificación). La innovación técnica clave es la interpretabilidad global: al compartir el mismo conjunto de prototipos entre todas las clases, dos clases se pueden comparar directamente por los prototipos comunes, algo que no ofrecen los clasificadores lineales ni los métodos de atribución por prototipos locales.

## Capacidades

- Clasificación de imágenes de grano fino (aves, coches, perros, aeronaves) con precisión competitiva frente a linear probe sobre el mismo backbone.
- Explicabilidad global por prototipos: cada predicción se justifica mediante parches reales de entrenamiento proyectados.
- Comparación entre clases a través de prototipos compartidos.
- Compatible con múltiples backbones congelados (DINOv2 S/B/L con registers, DINOv3 B/16, SigLIP 2 B/16, I-JEPA H/14).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imágenes).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificación de especies de aves en aplicaciones de ciencia ciudadana: el modelo alcanza 89,5 % top-1 en CUB-200-2011 (DINOv2-B/14 fine-tuned) y muestra los parches de entrenamiento que justifican cada predicción, lo que permite a ornitólogos auditar errores.
- Catalogación de vehículos en flotas o seguros: con 91,5 % en Stanford Cars, se puede integrar en pipelines de identificación de modelo y año, y la comparación por prototipos compartidos ayuda a distinguir modelos visualmente similares.
- Identificación de razas de perro en apps veterinarias o de adopción: 87,6 % en Stanford Dogs con explicaciones basadas en partes concretas (hocico, orejas, pelaje).
- Reconocimiento de aeronaves en contextos de defensa o aviación civil: 82,6 % en FGVC-Aircraft, con trazabilidad de la decisión mediante prototipos proyectados a parches reales.
- Auditoría de sesgos en clasificadores de imagen: al estar los prototipos anclados a parches de entrenamiento, se puede inspeccionar qué regiones de la imagen activan cada clase y detectar atajos espurios.
- Investigación en explainable AI: el repo incluye 86 checkpoints de baselines (linear probe, etc.) sobre DINOv2-B/14 con las mismas semillas, lo que facilita reproducir la tabla principal del paper.
- Despliegue en entornos con requisitos regulatorios de explicabilidad (sanidad, seguros, automoción): la justificación por prototipos compartidos entre clases es más auditable que una atribución post-hoc.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) para DINOv2-B/14 con 200 prototipos (6 por clase), media sobre semillas:

| Dataset | Top-1 accuracy (%) |
|---|---|
| CUB-200-2011 | 89,1 |
| Stanford Cars | 91,1 |
| Stanford Dogs | 86,9 |
| FGVC-Aircraft | 81,5 |
| ImageNet-1k | 81,5 |

Resultados completos por backbone y etapa (projected / fine-tuned), 200 prototipos con 6 por clase:

| Backbone | Etapa | CUB-200-2011 | Stanford Cars | Stanford Dogs | FGVC-Aircraft | CUB uncropped |
|---|---|---|---|---|---|---|
| DINOv2-B/14 | projected | 89,1 ± 0,2 | 91,1 ± 0,3 | 86,9 ± 0,4 | 81,5 ± 0,9 | 85,8 ± 0,2 |
| DINOv2-B/14 | fine-tuned | 89,5 ± 0,3 | 91,5 ± 0,2 | 87,6 ± 0,3 | 82,6 ± 0,8 | 86,5 ± 0,3 |
| DINOv2-S/14 | projected | 85,8 ± 0,3 | 84,4 ± 0,2 | 81,5 ± 0,1 | 75,2 ± 0,6 | 81,0 ± 0,2 |
| DINOv2-S/14 | fine-tuned | 86,4 ± 0,3 | 85,5 ± 0,2 | 82,4 ± 0,1 | 76,9 ± 0,6 | 82,3 ± 0,1 |
| DINOv2-L/14 | projected | 85,0 ± 0,3 | 89,6 ± 0,8 | 85,8 ± 0,4 | 81,7 ± 0,9 | 82,5 ± 1,1 |
| DINOv2-L/14 | fine-tuned | 85,5 ± 0,3 | 90,3 ± 0,7 | 86,9 ± 0,2 | 83,1 ± 0,9 | 83,5 ± 0,9 |
| DINOv3 ViT-B/16 | projected | 88,3 ± 0,2 | 93,3 ± 0,1 | 87,4 ± 0,2 | 87,0 ± 0,6 | 85,1 ± 0,4 |
| DINOv3 ViT-B/16 | fine-tuned | 88,5 ± 0,2 | 93,4 ± 0,1 | 87,7 ± 0,1 | 87,4 ± 0,6 | 85,7 ± 0,5 |
| SigLIP 2 B/16 | projected | 78,8 ± 0,4 | 93,5 ± 0,3 | 81,0 ± 0,3 | 80,5 ± 0,6 | 75,1 ± 0,4 |
| SigLIP 2 B/16 | fine-tuned | 79,6 ± 0,3 | 93,8 ± 0,2 | 81,9 ± 0,2 | 82,0 ± 0,3 | 76,7 ± 0,4 |
| I-JEPA ViT-H/14 | projected | 60,8 ± 0,9 | 38,9 ± 0,9 | 79,2 ± 0,3 | 56,6 ± 1,8 | 47,9 ± 0,8 |
| I-JEPA ViT-H/14 | fine-tuned | 62,6 ± 0,6 | 43,2 ± 1,0 | 79,6 ± 0,2 | 60,5 ± 1,2 | 50,5 ± 0,7 |

Con presupuesto de 100 prototipos (5 por clase), DINOv2-B/14 obtiene: 88,7 ± 0,5 (CUB), 90,3 ± 0,6 (Cars), 86,9 ± 0,1 (Dogs), 81,0 ± 1,4 (Aircraft), 82,4 ± 0,1 (ImageNet-1k) en etapa projected; y 89,1 ± 0,4, 90,8 ± 0,7, 87,1 ± 0,2, 81,6 ± 1,1, 83,1 ± 0,2 en etapa fine-tuned.

Baseline de linear probe sobre DINOv2-B/14 (mismas semillas): 89,7 ± 0,1 (CUB), 91,3 ± 0,1 (Cars), 86,9 ± 0,0 (Dogs), 72,0 ± 0,3 (Aircraft), 81,1 ± 0,3 (ImageNet-1k). ProtoQPM iguala o supera al linear probe en Dogs, Aircraft e ImageNet-1k, y queda ligeramente por debajo en CUB y Cars.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, un ViT-B/14 con adaptador MLP y 200 prototipos ronda los 0,5-1 GB en fp32 y menos en fp16, pero el autor no publica cifras.
- GPU recomendadas: no disponibles. Cualquier GPU con soporte PyTorch (A100, H100, RTX 4090, RTX 3090) debería bastar para inferencia; el repo de 9,3 GB agrupa seis backbones y 86 checkpoints de baseline, por lo que el almacenamiento es el principal requisito.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM para un único checkpoint, aunque no hay cifras oficiales.
- Opciones de despliegue: PyTorch (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros clasificadores interpretables por prototipos (ProtoPNet, TesNet, etc.) en la información proporcionada. La model card sí incluye un baseline de linear probe sobre el mismo backbone DINOv2-B/14:

| Modelo | CUB-200-2011 | Stanford Cars | Stanford Dogs | FGVC-Aircraft | ImageNet-1k | Licencia |
|---|---|---|---|---|---|---|
| ProtoQPM (DINOv2-B/14, fine-tuned) | 89,5 | 91,5 | 87,6 | 82,6 | 83,4 | MIT |
| Linear probe (DINOv2-B/14) | 89,7 | 91,3 | 86,9 | 72,0 | 81,1 | No disponible |

ProtoQPM supera al linear probe en Aircraft (+10,6 puntos), ImageNet-1k (+2,3) y Dogs (+0,7), y queda ligeramente por debajo en CUB (-0,2) y Cars (-0,2), manteniendo interpretabilidad global por prototipos.

## Limitaciones y advertencias

- Los resultados del model-index están marcados como `verified: false`; son cifras declaradas por el autor, no verificadas de forma independiente.
- El rendimiento depende fuertemente del backbone: con I-JEPA ViT-H/14 cae a 62,6 % en CUB y 43,2 % en Cars, muy por debajo de DINOv2/DINOv3.
- Los modelos `cub` se entrenaron y evaluaron sobre imágenes recortadas a bounding boxes; el código público recorta las imágenes al cargarlas, lo que produce ligeras diferencias de accuracy respecto al paper (p. ej. DINOv2-B/14: 89,5 en código público frente a 89,1 en imágenes del paper).
- No es un modelo generativo: no sirve para texto, código, razonamiento, tool calling ni agentes.
- No se documentan sesgos conocidos ni riesgos de alucinación en la model card; al ser un clasificador, el riesgo principal es la confusión entre clases visualmente similares.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero conviene revisar las licencias de los backbones subyacentes (DINOv2, DINOv3, SigLIP 2, I-JEPA), que pueden tener términos propios.
- El repo de 9,3 GB incluye seis backbones y 86 checkpoints de baseline; descargar el repo completo no es necesario si solo se quiere un checkpoint concreto.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zimmerro/ProtoQPM
- Paper (arXiv): https://arxiv.org/abs/2612.18322
- Código: https://github.com/RobertZimm/ProtoQPM
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-base

# oteam/rfdiffusion-inpaint-seq

## Resumen

RFdiffusion (variante inpaint-seq) es un modelo de difusión para la generación de esqueletos proteicos (backbones) condicionado por secuencia, distribuido por el equipo OFoldX bajo el identificador `oteam/rfdiffusion-inpaint-seq`. No es un modelo de lenguaje: es una implementación no oficial del RFdiffusion original de Watson et al. (Nature, 2023), un sistema de diseño de proteínas de novo desarrollado en el laboratorio de David Baker que invierte un proceso de difusión sobre marcos de residuos proteicos con un denoiser de estilo RoseTTAFold y actualizaciones estructurales SE(3)-equivariantes.

Esta variante concreta (`InpaintSeq_ckpt.pt`) está especializada en inpainting condicionado por secuencia: permite fijar motivos estructurales y secuencias conocidas y generar el resto del esqueleto proteico alrededor de ellos. El modelo tiene aproximadamente 60,9 millones de parámetros según los pesos en safetensors (59,892 M según la model card con el vocabulario de tokens de OFoldX), emplea 32 bloques principales, 4 bloques extra y 4 de refinamiento, con tamaños de MSA de 256 y de pares de 128, y 50 pasos de difusión.

Su relevancia es doble: por un lado, reproduce en código abierto (AGPL-3.0) una de las herramientas más influyentes del diseño computacional de proteínas; por otro, lo integra en la librería `ofoldx`, lo que facilita su uso desde Python con pipelines declarativos. La adopción es todavía muy baja (15 descargas, 0 likes en el momento de la consulta), lo que refleja que se trata de un artefacto reciente y de nicho dentro del ecosistema de biología estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión SE(3)-equivariante sobre marcos de residuos proteicos con denoiser de estilo RoseTTAFold |
| Parametros totales | 60.894.129 (safetensors); 59,892 M según la model card con vocabulario OFoldX |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre contigs y motivos estructurales) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RFdiffusion invierte un proceso de difusión sobre marcos de residuos proteicos. El sampler combina difusión gaussiana de traslación sobre los carbonos alfa con difusión de rotación IGSO(3), y el denoiser emplea actualizaciones estructurales SE(3)-equivariantes con un backbone de tipo RoseTTAFold. El modelo se condiciona mediante características de secuencia, MSA (tamaño 256), pares (tamaño 128), plantillas y paso de difusión (timestep). La variante inpaint-seq añade condicionamiento por secuencia, lo que permite fijar residuos con identidad conocida y generar el resto del esqueleto.

El entrenamiento parte de un ajuste fino de RoseTTAFold sobre estructuras proteicas del PDB, incluyendo monómeros y complejos. El modelo aprende a eliminar ruido de marcos de residuos con self-conditioning a lo largo de los pasos de difusión. La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset, y no menciona explícitamente etapas de RLHF o DPO (no aplicables en este dominio). La innovación técnica central es la combinación de difusión sobre traslación y rotación con equivarianza SE(3), que respeta la geometría tridimensional de la cadena proteica.

## Capacidades

- Generación de esqueletos proteicos de novo a partir de especificaciones de contigs (segmentos generados con longitud definida).
- Inpainting condicionado por secuencia: fija motivos y secuencias conocidas y genera el resto de la estructura.
- Scaffolding de motivos estructurales opcionales.
- Condicionamiento por MSA, pares y plantillas para guiar la generación.
- Generación con identidad de residuo desconocida (`UNK`), pensada para acoplarse a un modelo de diseño de secuencia como ProteinMPNN.
- Control mediante semilla (`seed`) para reproducibilidad de muestras.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo biológico especializado.

## Casos de uso

- Diseño de proteínas de novo: generar esqueletos de longitud controlada (por ejemplo, 100 residuos) mediante un pipeline declarativo de `ofoldx`, útil para explorar el espacio conformacional antes de asignar secuencia con ProteinMPNN.
- Scaffolding de motivos funcionales: fijar un sitio activo o un motivo estructural conocido y generar el resto del esqueleto que lo sostiene, gracias al condicionamiento por motivos e inpainting.
- Inpainting condicionado por secuencia: reconstruir o completar regiones de una estructura proteica manteniendo la secuencia de las zonas fijadas, útil en rediseño de proteínas existentes.
- Diseño de binders y complejos (variantes complejas del mismo proyecto): generar esqueletos compatibles con una interfaz de unión; esta variante concreta se centra en inpainting de secuencia y se combinaría con las variantes `complex-base` o `complex-beta`.
- Flujos de diseño computacional en investigación académica: integrar el modelo en scripts de Python con `ofoldx` para generar candidatos que después se filtran con predictores de estructura (AlphaFold, RoseTTAFold) y se validan experimentalmente.
- Prototipado rápido en pipelines de biología sintética: generar un lote de esqueletos candidatos con semillas distintas para cribar estabilidad y plegabilidad antes de sintetizar.
- Docencia y reproducción de resultados: al ser una implementación abierta de un método publicado en Nature, sirve para reproducir y estudiar el algoritmo de difusión proteica en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (por ejemplo, éxito de diseño, RMSD, diversidad) para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~60,9 M de parámetros, el peso en precisión completa ocupa del orden de 0,24 GB, aunque el consumo real depende del tamaño de la proteína, del MSA y de los 50 pasos de difusión.
- GPU recomendadas: no disponible. Por el tamaño del modelo, una GPU consumer moderna (por ejemplo, RTX 4090) debería ser suficiente para muchas configuraciones, pero no se confirma en la documentación.
- ¿Cabe en GPU consumer? Probable por el número de parámetros, pero no confirmado oficialmente.
- Opciones de despliegue: la vía documentada es la librería `ofoldx` (`pip install ofoldx`) con su pipeline `design`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion-inpaint-seq | ~60,9 M | Difusión SE(3) con inpainting por secuencia (implementación no oficial) | No aplica | AGPL-3.0 | Hugging Face, librería `ofoldx` |
| RosettaCommons/RFdiffusion (oficial) | No disponible | Difusión SE(3) para diseño de novo y scaffolding | No aplica | No disponible en la información | GitHub oficial |
| oteam/rfdiffusion-base | ~59,892 M | Difusión SE(3) para generación de novo y scaffolding de motivos | No aplica | AGPL-3.0 | Hugging Face, `ofoldx` |
| oteam/rfdiffusion-complex-base | ~59,892 M | Difusión SE(3) para diseño de complejos y binders | No aplica | AGPL-3.0 | Hugging Face, `ofoldx` |

## Limitaciones y advertencias

- Implementación no oficial: la model card la redacta el equipo OFoldX, no los autores originales de RFdiffusion; la validez de los pesos debe contrastarse con el repositorio oficial.
- Los residuos generados tienen identidad desconocida (`UNK`); es necesario un modelo de diseño de secuencia (por ejemplo, ProteinMPNN) para asignar aminoácidos.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y las filas de idiomas y contexto no aplican.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial o la integración en servicios en red requiere revisión legal.
- Riesgo de generar esqueletos no plegables o inestables; se recomienda filtrar con predictores de estructura y validación experimental.
- Sesgos derivados del PDB: la distribución de estructuras de entrenamiento puede infrarepresentar ciertas familias proteicas.
- Adopción muy baja (15 descargas, 0 likes) y fecha de creación reciente; la madurez y el soporte de la comunidad son limitados.
- No se publican métricas de rendimiento ni detalles completos del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Documentación de OFoldX: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial de RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- Variante base: https://huggingface.co/oteam/rfdiffusion-base
- Variante base (epoch 8): https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante complex-base: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante complex-beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante complex-fold-base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante inpaint-seq-fold: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante active-site: https://huggingface.co/oteam/rfdiffusion-active-site

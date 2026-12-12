# oteam/rfdiffusion-complex-base

## Resumen

RFdiffusion (variante complex-base) es un modelo de difusion para la generacion de esqueletos proteicos (backbones) desarrollado originalmente por el laboratorio de David Baker y reimplementado de forma no oficial por el equipo OFoldX (usuario `oteam` en Hugging Face). Resuelve el problema del diseno de novo de estructuras proteicas y, en esta variante concreta, el diseno de complejos proteicos y binders: dado un conjunto de especificaciones de contig y motivos estructurales opcionales, genera coordenadas de backbone tridimensionales coherentes.

Tecnicamente es un modelo de difusion SE(3)-equivariante sobre marcos de residuos proteicos, con un denoiser de estilo RoseTTAFold de 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento. El sampler combina difusion gaussiana de traslacion sobre carbonos alfa con difusion de rotacion IGSO(3), y se condiciona mediante caracteristicas de secuencia, MSA (tamano 256), pares (tamano 128), plantillas y timestep, con 50 pasos de difusion.

El modelo cuenta con aproximadamente 60,9 millones de parametros (segun los pesos en safetensors; la model card indica 59,892 M con el vocabulario de tokens de OFoldX). Es relevante porque ofrece una implementacion practica y empaquetada del RFdiffusion original dentro del ecosistema OFoldX, con variantes especializadas para scaffolding de motivos, diseno de binders ricos en beta, inpainting condicionado por secuencia y scaffolding de sitio activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion SE(3)-equivariante sobre marcos de residuos, con denoiser estilo RoseTTAFold (32 bloques principales, 4 extra, 4 de refinamiento) |
| Parametros totales | 60.894.129 (safetensors); 59,892 M segun model card con vocabulario OFoldX |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionado por tamano de MSA de 256 y pares de 128) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de estructura proteica, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Pasos de difusion | 50 |
| Libreria | ofoldx |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

RFdiffusion invierte un proceso de difusion sobre marcos de residuos proteicos. El denoiser sigue la arquitectura de RoseTTAFold y aplica actualizaciones estructurales SE(3)-equivariantes, de modo que las predicciones respetan la simetria rotacional y traslacional del espacio tridimensional. El sampler acopla difusion gaussiana sobre la traslacion de los carbonos alfa con difusion de rotacion sobre el grupo IGSO(3), y utiliza self-conditioning a lo largo de los pasos de difusion. Las caracteristicas de condicionamiento incluyen secuencia, MSA (tamano 256), pares (tamano 128), plantillas y el timestep.

El modelo se obtiene por fine-tuning a partir de RoseTTAFold sobre estructuras proteicas del PDB, incluyendo monomeros y complejos proteicos. Esta variante `complex-base` corresponde al checkpoint `Complex_base_ckpt.pt` del repositorio original y esta orientada al diseno de complejos y binders. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO (no aplicables a este tipo de modelo). La model card indica explicitamente que se trata de una implementacion no oficial y que el equipo original de RFdiffusion no participo en su redaccion.

## Capacidades

- Generacion de esqueletos proteicos de novo a partir de especificaciones de contig (longitud y segmentos definidos).
- Diseno de complejos proteicos y binders (variante `complex-base`).
- Scaffolding de motivos estructurales: incorporacion de fragmentos estructurales conocidos dentro de un backbone generado.
- Condicionamiento por secuencia, MSA, pares y plantillas durante la difusion.
- Generacion de estructuras con residuos de identidad desconocida (`UNK`), que requieren un modelo posterior de diseno de secuencia (por ejemplo, ProteinMPNN) para asignar aminoacidos.
- Difusion equivariante SE(3) con 50 pasos, adecuada para generar coordenadas tridimensionales fisicamente plausibles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo especializado en estructura proteica.

## Casos de uso

- Diseno de binders proteicos: la variante `complex-base` permite generar esqueletos de proteinas que se unan a una diana concreta, usando el condicionamiento por motivos y contigs para fijar la interfaz de union.
- Scaffolding de motivos funcionales: se puede integrar un sitio activo o epítopo conocido dentro de un nuevo backbone, util para trasplantar funciones entre proteinas.
- Diseno de novo de proteinas monomericas: generacion de backbones de longitud controlada (por ejemplo, 100 residuos) que sirven como punto de partida para pipelines de diseno de secuencia con ProteinMPNN.
- Descubrimiento de candidatos terapeuticos: generacion de esqueletos de binders contra dianas de interes para su posterior filtrado y validacion experimental.
- Investigacion en diseno computacional de proteinas: reproduccion de experimentos del paper original de RFdiffusion dentro del ecosistema OFoldX, con checkpoints empaquetados y API en Python.
- Generacion de librerias estructurales para cribado in silico: produccion masiva de backbones diversos que alimenten pipelines de plegado y scoring (AlphaFold, RoseTTAFold) antes de la sintesis.
- Docencia y prototipado: uso de la API `ofoldx.pipeline("design", ...)` para experimentar con difusion estructural sin necesidad de reimplementar el sampler.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~61 M de parametros y un repo de 0,2 GB, el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque el consumo real depende del tamano del backbone, del MSA (256) y de los pares (128).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente, dado el reducido numero de parametros.
- Opciones de despliegue: libreria `ofoldx` (instalacion via `pip install ofoldx`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion-complex-base | ~60,9 M | MSA 256, pares 128, 50 pasos de difusion | Diseno de complejos y binders | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/rfdiffusion-base | ~59,9 M | MSA 256, pares 128, 50 pasos | Generacion de novo y scaffolding de motivos | AGPL-3.0 | Hugging Face (OFoldX) |
| RFdiffusion original (RosettaCommons) | No disponible | Mismo esquema de difusion | Diseno de proteinas y complejos | No disponible en la informacion | GitHub (RosettaCommons/RFdiffusion) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte que el equipo original de RFdiffusion no escribio ni reviso esta model card; los pesos son una reimplementacion del equipo OFoldX.
- Los residuos generados tienen identidad `UNK`; es obligatorio usar un modelo de diseno de secuencia (por ejemplo, ProteinMPNN) para obtener secuencias reales.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en productos derivados puede requerir liberar el codigo bajo la misma licencia. Revisar antes de integrar en produccion.
- Riesgo de estructuras no fisicamente plausibles o no plegables: como todo modelo generativo de difusion, requiere validacion posterior con plegado y scoring.
- Sin datos publicados de benchmarks en la informacion disponible, por lo que no se puede verificar el rendimiento frente al RFdiffusion original.
- Dependencia de la libreria `ofoldx` y de su version concreta; la API puede cambiar.
- No es un modelo linguistico: no soporta idiomas, tool calling ni agentes.
- No se documentan sesgos especificos; el sesgo potencial proviene de la distribucion del PDB usado en el fine-tuning (sobrerrepresentacion de ciertas familias proteicas).
- Fecha de creacion del repo (2026-12-11) y bajo numero de descargas (13): ecosistema joven y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion-complex-base
- Variante base: https://huggingface.co/oteam/rfdiffusion-base
- Variante base-epoch8: https://huggingface.co/oteam/rfdiffusion-base-epoch8
- Variante complex-beta: https://huggingface.co/oteam/rfdiffusion-complex-beta
- Variante complex-fold-base: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Variante inpaint-seq: https://huggingface.co/oteam/rfdiffusion-inpaint-seq
- Variante inpaint-seq-fold: https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
- Variante active-site: https://huggingface.co/oteam/rfdiffusion-active-site
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Repositorio original RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- Paper: https://doi.org/10.1038/s41586-023-06415-8
- Documentacion OFoldX: https://ofoldx.valtech.ai/
- PDB: https://www.rcsb.org/

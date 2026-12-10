# RNA-Structure-AI-HHMI/nucleo

## Resumen

Nucleo es un modelo de co-folding para ARN y sus complejos, desarrollado por Stanford University, el Howard Hughes Medical Institute (HHMI) y NVIDIA. Parte de AlphaFold 3 y de su reproduccion de pesos abiertos Protenix (ByteDance), e incorpora decisiones de diseno especificas para ARN: alineamientos y plantillas de secuencia adaptados al ARN, modulos nuevos para condicionar la prediccion con plantillas 3D, restricciones de contacto y reactividad quimica, y autodestilacion a partir de mas de 800.000 estructuras de ARN predichas. Resuelve el problema de la prediccion de estructura 3D de ARN, un dominio historicamente menos maduro que la prediccion de proteinas.

El modelo se distribuye como un conjunto de checkpoints (un checkpoint por defecto post-CASP, una flota de cinco checkpoints CASP y dos especialistas) y se acompana de un flujo de trabajo denominado Agentic Folding, en el que un agente de IA investiga la literatura sobre la diana, cura las entradas del modelo y selecciona entre las predicciones generadas.

La relevancia actual radica en que traslada el paradigma de co-folding de AlphaFold 3 al ARN con adaptaciones propias y publica pesos, codigo y datos de evaluacion bajo licencia Apache 2.0, lo que facilita su uso y verificacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-folding basada en AlphaFold 3 / Protenix (prediccion conjunta de estructura de ARN y complejos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de estructura, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), con fichero `<name>.nucleo_config.yaml` asociado a cada checkpoint |

## Arquitectura y entrenamiento

Nucleo es un modelo de co-folding que predice la estructura 3D de ARN y de sus complejos junto con su confianza y su reactividad quimica. Se construye sobre AlphaFold 3 y su reproduccion de pesos abiertos Protenix, con modificaciones orientadas al ARN: alineamientos de secuencia y plantillas especificos de ARN, modulos nuevos para condicionar la prediccion con plantillas 3D, restricciones de contacto y datos de reactividad quimica.

El entrenamiento incluye un proceso de autodestilacion a partir de mas de 800.000 estructuras de ARN predichas. El repositorio distribuye ocho checkpoints de aproximadamente 1,5 GB cada uno (12,4 GB en total): el checkpoint post-CASP, la flota CASP compuesta por cinco checkpoints (PDB-1, PDB-2, Distilled-1, Distilled-2 y Distilled-3) que se ejecutan conjuntamente y se agregan, y dos especialistas (contacto, y plantilla de atomos con contactos). No se detalla en la informacion disponible el numero exacto de tokens ni la composicion completa del dataset de entrenamiento.

## Capacidades

- Prediccion de estructura 3D de ARN a partir de secuencia.
- Co-folding de complejos de ARN con ligandos.
- Condicionamiento opcional con alineamientos de ARN, plantillas 3D, mapas de contacto y datos de reactividad quimica.
- Prediccion de confianza de la estructura generada.
- Prediccion de reactividad quimica.
- Flota de checkpoints que se ejecutan en conjunto y se agregan para mejorar la precision global.
- Especialistas para forzar que las predicciones sigan contactos de entrada o plantillas de atomos y contactos.
- Integracion en el flujo Agentic Folding, donde un agente de IA cura entradas y selecciona predicciones.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes conversacionales; el modelo es especifico de biologia estructural.

## Casos de uso

- Prediccion de estructura secundaria y terciaria de ARN: dado un transcrito, el modelo genera una estructura 3D con su confianza, util para priorizar dianas experimentales.
- Modelado de complejos ARN-ligando: el co-folding permite predecir la union de pequenas moleculas al ARN, relevante en el diseno de farmacos que actuan sobre ARN.
- Integracion de datos experimentales dispersos: el condicionamiento con mapas de contacto, reactividad quimica y plantillas 3D permite incorporar informacion de experimentos de laboratorio para refinar la prediccion.
- Cribado estructural a gran escala: la flota CASP y el checkpoint post-CASP permiten procesar lotes de secuencias y agregar predicciones para obtener mayor precision global.
- Flujos asistidos por agente: el workflow Agentic Folding usa un agente para recopilar literatura sobre la diana, preparar las entradas y elegir entre las predicciones, adecuado para equipos que necesitan automatizar el analisis.
- Validacion y replicacion de resultados: el dataset publico `nucleo-eval` y los scripts de evaluacion permiten reproducir las metricas sobre dianas publicas y comparar con otros metodos.
- Docencia e investigacion en biologia estructural: pesos y codigo abiertos bajo Apache 2.0 facilitan el uso en entornos academicos sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; cada checkpoint pesa aproximadamente 1,5 GB (1,6 GB el post-CASP), por lo que el peso de los parametros es moderado, pero el consumo real depende de la longitud de la secuencia y del modo de ejecucion.
- GPU recomendadas: no se especifican en la informacion disponible. El repositorio incluye un kernel fusionado de layer-norm compilado para torch 2.7.1 y CUDA 12.8, lo que sugiere ejecucion en GPU NVIDIA con esa combinacion de versiones.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: el codigo propio del repositorio (scripts `fetch_weights.sh` y `fetch_eval_data.sh`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nucleo | Co-folding de ARN (basado en AlphaFold 3 / Protenix) | no disponible | no aplica | Apache 2.0 | Pesos y codigo abiertos |
| AlphaFold 3 | Co-folding de proteinas y complejos | no disponible | no aplica | no disponible | no disponible |
| Protenix | Reproduccion de pesos abiertos de AlphaFold 3 | no disponible | no aplica | Apache 2.0 | Pesos y codigo abiertos |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de biologia estructural: no es un modelo de lenguaje y no ofrece generacion de texto, codigo ni capacidades conversacionales.
- Precision limitada en ARN: la propia model card presenta la mejora como "precision global mejorada", lo que implica que la prediccion de estructura de ARN sigue siendo un problema abierto y sujeto a error.
- Dependencia de entradas auxiliares: el rendimiento puede variar segun la calidad de los alineamientos, plantillas 3D, contactos y datos de reactividad aportados.
- Riesgo de sobreajuste a las estructuras de autodestilacion: el entrenamiento con mas de 800.000 estructuras predichas puede introducir sesgos hacia patrones presentes en esas predicciones.
- Requisitos de version: el kernel opcional esta compilado para torch 2.7.1 y CUDA 12.8; otras combinaciones requieren compilar o usar el fallback de torch.
- Dependencia de datos externos: el diccionario de componentes quimicos (CCD) es necesario en cada ejecucion y se distribuye como espejo de datos wwPDB (CC0).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion y la licencia; el modelo deriva de Protenix (ByteDance, Apache 2.0) y el fichero `NOTICE` lista los proyectos de los que depende.
- No se documentan sesgos ni evaluaciones multilingues porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/RNA-Structure-AI-HHMI/nucleo
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.12.07.771142v1
- Codigo: https://github.com/RNA-Structure-AI-HHMI/nucleo
- Dataset de evaluacion: https://huggingface.co/datasets/RNA-Structure-AI-HHMI/nucleo-eval
- Protenix (ByteDance): https://github.com/bytedance/Protenix

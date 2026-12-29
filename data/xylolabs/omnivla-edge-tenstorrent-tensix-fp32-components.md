# Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components

## Resumen

OmniVLA-Edge para Tenstorrent Tensix es un paquete de componentes de pesos derivado de NHirose/omnivla-edge, un modelo de navegacion robotica basado en vision y lenguaje (VLA, vision-language-action). Lo publica Xylolabs y su proposito es facilitar el despliegue de la politica de navegacion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole), no sobre GPU convencionales.

El repositorio no contiene un checkpoint completo entrenado desde cero, sino un subconjunto seleccionado de componentes de la politica original: tres ramas EfficientNet con BatchNorm plegada, proyecciones FiLM, el decodificador y las cabezas de salida, todo en FP32 y con ficheros safetensors. El tamano del repo es de 0,4 GB y la carpeta principal (`components-fp32/`) ocupa 0,36 GB.

Su relevancia ahora es practica: permite ejecutar la politica OmniVLA-Edge en hardware NPU de Tenstorrent con una fidelidad numerica practicamente identica a la referencia FP32 en CPU (RMSE normalizado maximo de 2,5e-06 en la rama CNN y PCC minimo superior a 0,999999999996). Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica VLA basada en EfficientNet (tres ramas) con proyecciones FiLM, decodificador y cabezas de salida |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (componentes en float32); el repo se etiqueta como relacion `quantized` respecto al modelo base |
| Idiomas soportados | en |
| Licencia | MIT (checkpoint original); codigo generico del loader bajo Apache 2.0 |
| Formato de pesos | safetensors (FP32), mas `component.json` con layouts matematicos y fronteras de entrada |

## Arquitectura y entrenamiento

El paquete expone componentes de una politica de navegacion robotica OmniVLA-Edge. La parte visual se compone de tres ramas EfficientNet con BatchNorm plegada en los pesos, seguidas de proyecciones FiLM (Feature-wise Linear Modulation) que condicionan las caracteristicas visuales, un decodificador y cabezas de salida. El fichero `component.json` documenta los layouts matematicos y las fronteras de entrada de cada componente, lo que permite ensamblar el grafo de inferencia fuera del checkpoint original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas de decodificacion o atencion en esta ficha. La contribucion tecnica de este repositorio es la conversion y empaquetado de los componentes a FP32 para NPU Tensix, con verificacion numerica frente a la referencia FP32 en CPU.

## Capacidades

- Navegacion robotica guiada por vision y lenguaje (pipeline `robotics`), orientada a tareas de navegacion en entornos.
- Procesamiento visual mediante tres ramas EfficientNet independientes con modulacion FiLM.
- Decodificacion y generacion de salidas de accion a traves del decodificador y las cabezas incluidas.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante `tt-metal`.
- Carga e inspeccion independiente de cada componente con `safetensors` y PyTorch.
- Soporte de agentes de codigo para el arranque rapido mediante un prompt de descarga y carga de pesos.
- Capacidades de tool calling, agentes multi-paso, modo thinking, audio o vision generativa: no disponibles en la informacion proporcionada.

## Casos de uso

- Navegacion autonoma en robotica movil: el paquete permite desplegar la politica OmniVLA-Edge sobre NPU Tensix en robots con hardware Tenstorrent, sustituyendo la inferencia en GPU por aceleradores de bajo consumo.
- Prototipado en simulacion: cargando los componentes en CPU con el loader incluido se puede validar el grafo de la politica antes de portarlo a `tt-metal`, gracias a que la fidelidad numerica frente a la referencia FP32 es practicamente exacta.
- Investigacion en politicas VLA: al exponer por separado las ramas EfficientNet, las proyecciones FiLM, el decodificador y las cabezas, permite experimentar con modulacion de caracteristicas o reemplazar componentes sin reentrenar todo el modelo.
- Integracion en pipelines de robotica con requisitos de determinismo: el uso de FP32 en todos los componentes evita la variabilidad introducida por cuantizaciones de menor precision en la fase de despliegue.
- Evaluacion comparativa de hardware: el mismo paquete sirve para medir latencia y throughput de Tensix frente a CPU o GPU en una carga de navegacion realista.
- Auditoria de conversiones de pesos: `component.json` y las metricas de comparacion numerica permiten verificar que una conversion a Tensix no introduce degradacion (RMSE normalizado maximo 2,5e-06 en CNN, 6,3e-07 en FiLM, 0 en decoder).
- Formacion y documentacion interna: el prompt de arranque rapido para agentes de codigo facilita que un equipo reproduzca la carga de pesos sin conocer el formato de componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento numerico es la comparacion de fidelidad frente a la referencia FP32 en CPU:

| Componente | RMSE normalizado maximo | PCC minimo |
|---|---|---|
| CNN (tres ramas EfficientNet) | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decoder | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 0,4 GB y la carpeta `components-fp32/` 0,36 GB en FP32; la memoria de inferencia real depende del grafo completo de la politica, no disponible.
- GPU recomendadas: no aplica como objetivo principal; el paquete esta preparado para NPU Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU consumer: si, por tamano de pesos (0,36 GB en FP32), aunque el loader y los componentes estan pensados para Tensix y CPU.
- Opciones de despliegue: `tt-metal` (tenstorrent/tt-metal) para Tensix; PyTorch y safetensors para carga en CPU; loader incluido `components-fp32/load_components.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components | no disponible | no disponible | Componentes FP32 de politica VLA para Tensix | MIT (checkpoint), Apache 2.0 (loader) | Hugging Face, 54 descargas |
| NHirose/omnivla-edge | no disponible | no disponible | Checkpoint original de politica VLA de navegacion | MIT | Hugging Face |
| Otros modelos VLA de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de proposito general: esta especializado en navegacion robotica y no ofrece generacion de texto, codigo ni razonamiento conversacional.
- Solo se incluyen componentes seleccionados de la politica original; no es un checkpoint autonomo listo para inferencia sin ensamblar el grafo completo.
- Idioma declarado: unicamente ingles (`en`).
- El repositorio se etiqueta como `quantized` respecto al modelo base, aunque los componentes se distribuyen en FP32; conviene verificar la correspondencia exacta con el checkpoint original.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT del checkpoint original se conserva en `LICENSE`, con cambios y fronteras de componentes documentados en `NOTICE`; el codigo generico del loader usa Apache 2.0 (`CODE_LICENSE`).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los del modelo base OmniVLA-Edge, no evaluados aqui.
- Para produccion en robotica real se recomienda validar el comportamiento de la politica en el entorno objetivo, ya que no se publican benchmarks de tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Codigo fuente OmniVLA: https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-edge-tenstorrent-tensix/
- tenstorrent/tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de herramientas Tensix BFP/GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

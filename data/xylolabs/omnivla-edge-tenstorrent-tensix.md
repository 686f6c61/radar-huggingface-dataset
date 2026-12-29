# Xylolabs/omnivla-edge-Tenstorrent-Tensix

## Resumen

OmniVLA-Edge-Tenstorrent-Tensix es un paquete de componentes de pesos derivado de NHirose/omnivla-edge, un modelo de navegacion robotica basado en vision y lenguaje (VLA, vision-language-action). Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y prepara los pesos para su despliegue en aceleradores Tensix (Wormhole y Blackhole) mediante el stack tt-metal.

El repositorio no contiene un modelo generativo completo, sino componentes seleccionados de la politica: tres ramas EfficientNet con BatchNorm fusionada, proyecciones FiLM, el decodificador y las cabezas de salida, todo en FP32 dentro de la carpeta `components-fp32/`. El peso total del repositorio es de 0,4 GB y el pipeline declarado es `robotics`.

Su relevancia radica en que ofrece una ruta de despliegue de un modelo VLA de navegacion sobre hardware NPU de Tenstorrent, con verificacion numerica frente a la referencia FP32 en CPU (RMSE normalizado maximo de 2,51e-06 en la rama CNN y correlacion PCC superior a 0,999999999996). La licencia es MIT y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con tres ramas EfficientNet, proyecciones FiLM y decodificador con cabezas de salida; componentes preparados para NPU Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en FP32; el tag `base_model_relation: quantized` indica relacion con el checkpoint base) |
| Idiomas soportados | en |
| Licencia | MIT (checkpoint fuente); codigo generico del cargador bajo Apache 2.0 |
| Formato de pesos | safetensors (FP32), con `component.json` para layouts matematicos y fronteras de entrada |

## Arquitectura y entrenamiento

La informacion disponible describe la composicion del paquete, no la arquitectura completa del modelo base. El repositorio incluye tres ramas EfficientNet con BatchNorm fusionada en los pesos, proyecciones FiLM (Feature-wise Linear Modulation), el decodificador y las cabezas de salida. Todo se distribuye en FP32 y se acompana de un archivo `component.json` que documenta los layouts matematicos y los limites de entrada de cada componente.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas del modelo base mas alla de su naturaleza VLA para navegacion. La verificacion numerica publicada compara los componentes FP32 con la referencia original en CPU: RMSE normalizado maximo de 2,5115232e-06 para la rama CNN, 6,31850881e-07 para FiLM y 0 para el decodificador, con PCC minimo superior a 0,999999999996.

## Capacidades

- Navegacion robotica guiada por vision y lenguaje, heredada del modelo base OmniVLA-Edge.
- Procesamiento de entrada visual mediante tres ramas EfficientNet con modulacion FiLM.
- Decodificacion de acciones a traves del decodificador y las cabezas de salida incluidas en el paquete.
- Ejecucion de componentes en aceleradores Tensix (Wormhole y Blackhole) mediante tt-metal.
- Carga e inspeccion de pesos individuales con safetensors y PyTorch (por ejemplo, la rama CNN con 492 tensores).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible; el modelo esta orientado a politica de navegacion, no a generacion de texto general.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Navegacion autonoma en robots moviles: el paquete proporciona las ramas de percepcion y el decodificador de acciones necesarios para ejecutar la politica OmniVLA-Edge sobre NPU Tensix, reduciendo la dependencia de GPU en el robot.
- Despliegue en hardware Tenstorrent Wormhole o Blackhole: los componentes FP32 estan preparados para tt-metal, lo que permite integrar la politica en plataformas con NPU Tensix en lugar de aceleradores convencionales.
- Validacion de fidelidad numerica: el repositorio incluye comparaciones frente a la referencia FP32 en CPU, util para verificar que la adaptacion a Tensix no introduce desviaciones significativas antes de pasar a produccion.
- Investigacion en VLA: los componentes separados (CNN, FiLM, decodificador) permiten inspeccionar y reutilizar partes de la politica en experimentos de navegacion o en estudios de modulacion FiLM.
- Integracion en pipelines de robotica con agentes de codigo: la model card incluye un prompt de inicio rapido para que un agente descargue los pesos y ejecute el cargador incluido, lo que facilita la puesta en marcha en entornos de desarrollo.
- Prototipado de bajo coste en robotica educativa o de laboratorio: el tamano de 0,4 GB y la licencia MIT facilitan la experimentacion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la comparacion numerica de los componentes FP32 frente a la referencia en CPU:

| Componente | RMSE normalizado maximo | PCC minimo |
|---|---|---|
| CNN (tres ramas EfficientNet) | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decodificador | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete de componentes ocupa 0,36 GB en FP32.
- GPU recomendadas: no aplica directamente; el destino son NPU Tensix (Wormhole, Blackhole) mediante tt-metal.
- Compatibilidad con GPU de consumo: no disponible; la carga en CPU es posible con PyTorch y safetensors para inspeccion.
- Opciones de despliegue: tt-metal (tenstorrent/tt-metal) para NPU Tensix; carga en CPU con el script `load_components.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tenstorrent-Tensix | Componentes VLA para NPU Tensix | no disponible | no disponible | MIT | Hugging Face, 54 descargas |
| NHirose/omnivla-edge | Modelo base VLA | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos VLA de navegacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio contiene componentes seleccionados de la politica, no un modelo completo listo para inferencia de extremo a extremo; es necesario combinarlos con el resto del pipeline de OmniVLA-Edge.
- Solo se declara soporte de ingles; no hay informacion sobre otros idiomas.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en navegacion real.
- La licencia MIT del checkpoint fuente permite uso comercial, pero el codigo generico del cargador de Xylolabs usa Apache 2.0; hay que respetar ambas.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La adaptacion esta orientada a NPU Tensix; el rendimiento en otros aceleradores no esta documentado.
- No hay informacion sobre latencia, throughput ni requisitos de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-edge-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Codigo fuente de OmniVLA: https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68

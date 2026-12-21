# Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components

## Resumen

OmniVLA-Edge for Tenstorrent Tensix es un paquete de componentes de politica (policy components) extraidos del modelo base NHirose/omnivla-edge y preparados por Xylolabs para su ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo de lenguaje generativo, sino de un conjunto de pesos FP32 pertenecientes a una politica de navegacion robotica basada en vision y lenguaje (VLA, Vision-Language-Action), orientada a tareas de navegacion en entornos reales.

El repositorio publica unicamente los componentes seleccionados de la politica: tres ramas EfficientNet con BatchNorm plegado, proyecciones FiLM, el decodificador y las cabezas de salida, todo en precision FP32 y en formato safetensors. El paquete ocupa 0,36 GB en disco (0,4 GB de repositorio completo) y esta pensado para integrarse en el stack tt-metal de Tenstorrent mediante el loader incluido.

Su relevancia radica en que facilita el despliegue de politicas VLA de navegacion sobre aceleradores Tensix de bajo consumo, un nicho emergente para robotica embebida. La fidelidad numerica frente a la referencia FP32 en CPU es muy alta (RMSE normalizado maximo de 2,51e-06 en las CNN y PCC minimo superior a 0,999999999996), lo que permite usar estos componentes como sustitucion directa en pipelines de inferencia robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica VLA (Vision-Language-Action) con ramas EfficientNet, proyecciones FiLM, decodificador y cabezas; componentes de red neuronal convolucional y atencion, no un LLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (unico formato publicado en este repo); el modelo base es referenciado como cuantizado respecto a NHirose/omnivla-edge |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (checkpoint fuente); codigo generico del loader de Xylolabs bajo Apache 2.0 |
| Formato de pesos | safetensors (FP32); carpeta `components-fp32/` |
| Tamano del repo | 0,4 GB (0,36 GB en `components-fp32/`) |
| Libreria | PyTorch |
| Pipeline | robotics |
| Modelo base | NHirose/omnivla-edge |

## Arquitectura y entrenamiento

El paquete contiene componentes de una politica de navegacion VLA: tres ramas EfficientNet con BatchNorm plegado en los pesos convolucionales, proyecciones FiLM (Feature-wise Linear Modulation) para condicionar caracteristicas visuales con embeddings de instruccion, un decodificador y cabezas de salida. El archivo `component.json` documenta los layouts matematicos y los limites de entrada de cada componente. El archivo `cnn-weights.safetensors` contiene 492 tensores.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base NHirose/omnivla-edge dentro de la informacion proporcionada. La innovacion tecnica destacable de esta release es la preparacion de los componentes para NPUs Tenstorrent Tensix (Wormhole, Blackhole) con fidelidad numerica verificada frente a la referencia FP32 en CPU: RMSE normalizado maximo de 2,5115232e-06 para las CNN, 6,31850881e-07 para FiLM y 0 para el decodificador, con PCC minimo superior a 0,999999999996.

## Capacidades

- Navegacion robotica guiada por vision e instrucciones en lenguaje natural (politica VLA).
- Procesamiento visual mediante tres ramas EfficientNet con normalizacion plegada.
- Condicionamiento por instruccion mediante proyecciones FiLM.
- Decodificacion de acciones y cabezas de salida para control de navegacion.
- Ejecucion sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) via tt-metal.
- Integracion con PyTorch y safetensors mediante el loader incluido.
- No es un modelo de generacion de texto ni soporta tool calling, function calling, agentes o razonamiento multi-paso.
- Capacidades multilingues: solo ingles (en).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Navegacion autonoma en robots moviles: los componentes permiten ejecutar la politica OmniVLA-Edge sobre NPUs Tensix de bajo consumo, adecuado para plataformas robotizadas con restricciones termicas y de energia.
- Robots de servicio en interiores: el modelo procesa imagenes de camara y sigue instrucciones en ingles para desplazarse entre puntos, aprovechando las ramas EfficientNet para percepcion visual eficiente.
- Prototipado en laboratorio con hardware Tenstorrent: el loader y `component.json` permiten validar la fidelidad numerica frente a la referencia FP32 en CPU antes de desplegar en Wormhole o Blackhole.
- Investigacion en VLA: los componentes aislados (CNN, FiLM, decoder, heads) facilitan experimentos de ablation o sustitucion de modulos en pipelines de investigacion.
- Integracion en stacks tt-metal: el paquete esta preparado para el ecosistema tenstorrent/tt-metal, util en proyectos que ya usan esa pila de aceleracion.
- Evaluacion comparativa de cuantizacion: al publicar FP32 con metricas de error frente a la referencia, sirve como baseline para medir el impacto de futuras cuantizaciones (BFP, GPTQ) sobre la politica.
- Demostraciones de navegacion en robotica educativa: el tamano reducido (0,36 GB) y la licencia MIT facilitan su uso en entornos academicos y proyectos comunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la comparacion numerica frente a la referencia FP32 en CPU:

| Componente | Max normalized RMSE | PCC minimo |
|---|---|---|
| CNN (tres ramas EfficientNet) | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decoder | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete de componentes FP32 ocupa 0,36 GB, por lo que el modelo completo en FP32 cabe holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican; el destino principal son NPUs Tenstorrent Tensix (Wormhole y Blackhole).
- Cabe en GPU consumer: si, dado el tamano reducido de los componentes (0,36 GB en FP32), aunque no se publican requisitos oficiales.
- Opciones de despliegue: tt-metal (tenstorrent/tt-metal) para NPUs Tensix; PyTorch y safetensors para ejecucion en CPU/GPU mediante el loader incluido (`load_components.py`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components | Componentes de politica VLA para Tensix | no disponible | no disponible | MIT | Hugging Face |
| NHirose/omnivla-edge | Politica VLA base | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos VLA de navegacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Solo soporta ingles (en) segun la model card.
- El paquete contiene unicamente componentes seleccionados de la politica; no incluye el modelo completo ni el codificador de lenguaje, por lo que no es autonomo por si solo.
- No se publican datos de entrenamiento, sesgos conocidos ni evaluaciones de rendimiento en tareas de navegacion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero no se documentan tasas de error en navegacion real.
- Restricciones de licencia: el checkpoint fuente declara MIT; el codigo generico del loader de Xylolabs usa Apache 2.0. Es necesario conservar los avisos de copyright y las notas de cambios en `LICENSE` y `NOTICE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio fue renombrado el 2026-11-27 desde `omnivla-edge-Tenstorrent-Tensix-FP32-Components`; las rutas de descarga deben usar `components-fp32/`.
- El modelo base figura como `base_model_relation: quantized`, aunque este repo publica FP32; conviene verificar la relacion exacta con el checkpoint original antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix-FP32-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-edge-tenstorrent-tensix/
- tenstorrent/tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de assets y codigo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Codigo fuente de OmniVLA: https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68

# Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components

## Resumen

FLUX.2-klein-4B-Tenstorrent-Tensix-Components es un repositorio de componentes de pesos derivado de black-forest-labs/FLUX.2-klein-4B, preparado por Xylolabs para su uso en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo completo: contiene unicamente un subconjunto de los pesos del denoiser en formato BF16 (7,41 GB en `denoiser-bf16/`), mientras que los operandos de condicionamiento y modulacion restantes, el codificador de texto y el VAE se omiten de forma deliberada.

El modelo base es un modelo de difusion de la familia FLUX.2 orientado a tareas de imagen a imagen (pipeline `image-to-image`), con 4B de parametros segun su denominacion. Este repositorio resulta relevante para desarrolladores que integran FLUX.2 klein en hardware Tenstorrent y necesitan los tensores del denoiser con los layouts exactos registrados en `component.json`.

La licencia declarada es Apache 2.0, heredada de la release fijada de Black Forest Labs, y el proyecto se presenta como una iniciativa comunitaria independiente sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser de FLUX.2 klein); arquitectura interna detallada no disponible |
| Parametros totales | 4B (segun denominacion del modelo base; recuento exacto no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos del denoiser); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con metadatos de layout en `component.json` y loader `load_components.py` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del denoiser ni el proceso de entrenamiento del modelo base. Se trata de una extraccion de pesos: el directorio `denoiser-bf16/` contiene un subconjunto seleccionado de los pesos del denoiser de FLUX.2-klein-4B en precision BF16, con un total de 7,41 GB. La integracion debe preservar los layouts de tensor registrados en `component.json` y aportar el resto de componentes de arquitectura y pipeline (condicionamiento, modulacion, codificador de texto y VAE), que no se incluyen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del denoiser en la informacion proporcionada.

## Capacidades

- Generacion y transformacion de imagenes mediante pipeline de imagen a imagen (segun el pipeline declarado del modelo base).
- Inferencia sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante los pesos preparados en BF16.
- Carga de componentes individuales mediante el loader `load_components.py`, que permite iterar sobre tensores concretos (por ejemplo, `ctx_emb`) e inspeccionar sus formas y tipos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, dado que se trata de un componente de un modelo de difusion y no de un modelo de lenguaje.
- El repositorio no es autonomo: requiere el resto de componentes del pipeline FLUX.2 klein para producir imagenes.

## Casos de uso

- Despliegue de FLUX.2 klein en hardware Tenstorrent: el repositorio proporciona los pesos del denoiser en BF16 con layouts compatibles con Tensix, lo que permite integrar el modelo en flujos de inferencia sobre Wormhole o Blackhole sin tener que convertir los tensores manualmente.
- Investigacion de cuantizacion y precision en NPU: al exponer los pesos del denoiser en BF16 junto con `component.json`, facilita experimentos de cuantizacion y validacion de precision en aceleradores Tensix.
- Integracion en pipelines de imagen a imagen: los tensores del denoiser pueden combinarse con el codificador de texto y el VAE del modelo base para tareas de edicion y transformacion de imagenes.
- Auditoria y trazabilidad de pesos: el repositorio incluye archivos `NOTICE` y `CODE_LICENSE` que documentan el origen, los cambios y el alcance del archivo, util para equipos que necesitan verificar procedencia en entornos regulados.
- Desarrollo de loaders personalizados: el script `load_components.py` sirve como referencia para construir cargadores propios que preserven los layouts de tensor exigidos por el pipeline.
- Prototipado en entornos de investigacion con hardware no convencional: permite evaluar el rendimiento del denoiser de FLUX.2 klein en NPUs Tenstorrent frente a GPUs convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 7,4 GB en disco (pesos del denoiser en BF16); el requisito de memoria en inferencia depende de los componentes adicionales del pipeline, que no se incluyen.
- GPU recomendadas: no aplica de forma directa; el repositorio esta preparado para NPUs Tenstorrent Tensix (Wormhole y Blackhole).
- Compatibilidad con GPU de consumo: no disponible. No se documenta ejecucion en GPUs convencionales con estos pesos.
- Opciones de despliegue: carga mediante PyTorch y safetensors con el loader `load_components.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Tenstorrent-Tensix-Components (este repo) | 4B (base) | No disponible | No disponible | Apache 2.0 | Hugging Face (componentes parciales) |
| black-forest-labs/FLUX.2-klein-4B | 4B | No disponible | No disponible | Apache 2.0 (segun el repo) | Hugging Face (modelo completo) |
| Otras variantes de FLUX.2 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva este repositorio, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo funcional completo: faltan los operandos de condicionamiento y modulacion restantes, el codificador de texto y el VAE, por lo que no puede ejecutarse de forma autonoma.
- Los pesos estan preparados especificamente para NPUs Tenstorrent Tensix (Wormhole y Blackhole); su uso en otros aceleradores no esta documentado.
- La integracion exige preservar los layouts de tensor de `component.json`; ignorarlos puede producir resultados incorrectos.
- El modelo base solo declara soporte para ingles.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto, al tratarse de un componente de difusion y no de un modelo de lenguaje.
- La licencia Apache 2.0 se hereda de la release fijada de Black Forest Labs; cualquier restriccion adicional del modelo base debe verificarse en su repositorio original.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio se renombro el 2026-11-27 (antes FLUX.2-klein-4B-Tenstorrent-Tensix-Components) y los archivos se movieron a `denoiser-bf16/`; scripts o enlaces antiguos pueden fallar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio del loader Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq

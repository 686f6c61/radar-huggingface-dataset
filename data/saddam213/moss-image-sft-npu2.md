# saddam213/MOSS-Image-SFT-NPU2

## Resumen

MOSS-Image-SFT-NPU2 es una conversión del modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-SFT para ejecutarse sobre NPUs AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el paquete .NET `TensorStack.FastFlowLM`. No es un modelo nuevo ni reentrenado: el autor, saddam213, ha reempaquetado los pesos en los formatos de bloque que leen los kernels del NPU, incluyendo los pesos del codificador de texto (text encoder) y del decodificador (decoder) que se ejecutan junto al modelo principal.

El objetivo es habilitar inferencia de texto-a-imagen local en hardware AMD Ryzen AI con NPU integrada, evitando la dependencia de GPU. El repositorio ocupa 22,1 GB (20,5 GB en 8 ficheros de pesos, configuración y tokenizador) y se distribuye bajo Apache 2.0. La model card impone una restricción territorial: no puede descargarse ni usarse desde California (EE. UU.) ni el Reino Unido, alegando normativa de gobernanza de IA (California Assembly Bill 853 y Senate Bill 1000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion texto-a-imagen convertido para NPU AMD XDNA2; no se detalla en la model card) |
| Parametros totales | no disponible (repo de 22,1 GB; no se desglosa el numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos reempaquetados en formatos de bloque para kernels NPU XDNA2; no se especifica la precision) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (con restriccion territorial adicional: no usar en California ni Reino Unido) |
| Formato de pesos | propietario TensorStack.FastFlowLM (repackeados para NPU XDNA2); no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base OpenMOSS-Team/MOSS-Image-SFT en los datos proporcionados mas alla de que es un modelo de texto-a-imagen. La conversion consiste en reempaquetar los pesos originales en los formatos de bloque que consumen los kernels del NPU AMD XDNA2, junto con los pesos del text encoder y del decoder que operan en paralelo durante la inferencia. El autor aclara explicitamente que no se ha reentrenado ni modificado el modelo original: es una conversion de pesos.

No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline texto-a-imagen).
- Ejecucion sobre NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) a traves de `TensorStack.FastFlowLM`.
- No soporta tool calling, function calling ni modo agente: es un modelo de imagen.
- Capacidades multilingues: no disponibles.
- Otras capacidades (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Generacion de imagenes local en portatiles AMD Ryzen AI 300: el modelo corre en la NPU integrada, lo que permite crear ilustraciones o prototipos visuales sin GPU dedicada ni conexion a servicios en la nube.
- Pipelines .NET de generacion visual: al integrarse mediante el paquete `TensorStack.FastFlowLM`, puede llamarse desde aplicaciones .NET para generar assets en tiempo de ejecucion (iconos, banners, placeholders).
- Prototipado de interfaces y contenido en entornos con restricciones de red: ejecucion completamente offline en el dispositivo, util cuando no se puede enviar el prompt a un servicio externo.
- Educacion y demostraciones de IA en hardware: permite ilustrar inferencia de difusion sobre NPU en cursos o talleres sin depender de GPUs NVIDIA.
- Generacion de variaciones de imagenes para diseno iterativo: al ejecutarse en local, la latencia no depende de cuotas de API, lo que facilita generar muchas variantes por prompt.
- Aplicaciones de escritorio human-in-the-loop: integracion en herramientas .NET de escritorio donde el usuario ajusta prompts y regenera imagenes sin salir de la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere una NPU AMD XDNA2: Ryzen AI 300 series o posteriores. No ejecuta en otras runtimes ni GPUs segun la model card.
- El repositorio ocupa 22,1 GB, por lo que se necesita al menos ese espacio en disco para alojar los pesos y ficheros auxiliares.
- VRAM: no disponible. La inferencia se realiza en la NPU, no en GPU.
- GPU recomendadas: no aplica; la model card indica que no funciona en otras runtimes.
- Capacidad en GPUs de consumo: no aplica (modelo para NPU AMD).
- Opciones de despliegue: unicamente `TensorStack.FastFlowLM` (paquete .NET), configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Plataforma | Parametros | Licencia | Restriccion de uso | Disponibilidad |
|---|---|---|---|---|---|
| saddam213/MOSS-Image-SFT-NPU2 | NPU AMD XDNA2 (Ryzen AI 300+) | no disponible | Apache 2.0 | No usar en California ni Reino Unido | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT (modelo base) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Otros modelos texto-a-imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restriccion territorial explicita en la model card: prohibido su descarga, acceso y uso por personas localizadas o residentes en California (EE. UU.) o el Reino Unido.
- Solo funciona en NPU AMD XDNA2 con `TensorStack.FastFlowLM`; no es portable a otros runtimes ni GPUs.
- Es una conversion de pesos, no un modelo reentrenado; la calidad de generacion depende integramente del modelo base OpenMOSS-Team/MOSS-Image-SFT.
- No hay informacion sobre sesgos, idiomas, resolucion de imagen soportada ni precision efectiva de los pesos reempaquetados.
- Riesgo de alucinacion visual y de generar contenido inapropiado o inexacto no documentado: al no haber guia de seguridad en la model card, debe validarse en produccion.
- La licencia Apache 2.0 no incluye garantias; el uso comercial esta permitido por la licencia pero sujeto a la restriccion territorial mencionada.
- Repositorio sin descargas ni likes en el momento de la ficha: poco validado por la comunidad.

## Enlaces

- [Hugging Face: saddam213/MOSS-Image-SFT-NPU2](https://huggingface.co/saddam213/MOSS-Image-SFT-NPU2)
- [Modelo base: OpenMOSS-Team/MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT)

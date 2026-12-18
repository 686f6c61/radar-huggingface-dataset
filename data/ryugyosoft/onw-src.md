# ryugyosoft/onw-src

## Resumen

`ryugyosoft/onw-src` no es un modelo de lenguaje, sino un repositorio de codigo fuente auxiliar del proyecto onw, una suite de aplicaciones para ejecutar modelos de IA sobre las NPU de Intel mediante OpenVINO. El repositorio agrupa las herramientas de compilacion, empaquetado y conversion de modelos que no se distribuyen dentro de las aplicaciones finales (onw, onw-music y onw-image), cuyas fuentes principales se publican en repositorios separados.

El contenido incluye scripts de creacion de paquetes de modelos (con cuantizacion NF4, GPTQ y REAP), el codigo fuente de `ink_cpu` (la libreria de calculo en CPU de Inkling), parches propios para el compilador de NPU (`npu_compiler`) y el plugin NPU de OpenVINO, utilidades de test y scripts de experimentacion y benchmark. Parte del material fue reconstruido a partir de registros de trabajo tras perderse, segun documenta el propio autor.

Su relevancia es acotada: no contiene pesos de modelos ni resultados de rendimiento, pero sirve como referencia tecnica para quien quiera replicar el pipeline de conversion y despliegue de modelos sobre NPU de Intel (Lunar Lake y Panther Lake) con OpenVINO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de codigo fuente, no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4, GPTQ, REAP, int8, fp8 (soportados por los scripts de conversion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene scripts, no pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni informacion sobre arquitectura de red, datos de entrenamiento o tecnicas de alineacion. Lo que contiene es infraestructura de software organizada en carpetas: `onw-model-build` (creacion, tarjetas y subida de modelos `*-onw`, `*-nf4-onw` y `*-onw-kit`), `onw-app-native` (fuente y build de `ink_cpu`), `npu-compiler` (parches y scripts de build del compilador de NPU), `openvino-npu-plugin` (parche de comparticion de pesos, referencia openvinotoolkit/openvino#39007), `onw-music` y `onw-image` (empaquetado y conversion int8/fp8), `onw-experiments` (benchmarks y mediciones), `remote-lunarlake` y `remote-ptl` (scripts de maquinas de test Lunar Lake y Panther Lake), `testkit` (ejecucion de tests de NPU con monitorizacion de tiempo, memoria y cuelgues), `linux-npukit` (build de OpenVINO para Linux), `nemotron-diffusion` (kit de exportacion y cuantizacion de Nemotron-Labs-Diffusion-3B) y `recovered-scratch` (scripts recuperados desde registros de trabajo).

Los scripts contienen rutas y nombres de maquina del entorno del autor (`%USERPROFILE%\r30`, `~/r30`), por lo que requieren adaptacion antes de su uso. El autor documenta en `RECOVERED_1207.md` que algunos scripts de `recovered-scratch`, `nemotron-diffusion` y `linux-npukit` se reconstruyeron el 2026-12-07 y que varios quedaron incompletos por falta de registros.

## Capacidades

- Exportacion y empaquetado de modelos para la suite onw, con soporte de cuantizacion NF4, GPTQ y REAP.
- Conversion de modelos para onw-image en int8 y fp8.
- Compilacion de modelos para NPU de Intel mediante parches propios sobre `npu_compiler` y el plugin NPU de OpenVINO.
- Ejecucion de calculo en CPU mediante la libreria `ink_cpu` (Inkling).
- Utilidades de test de NPU con vigilancia de tiempo de ejecucion, consumo de memoria y deteccion de cuelgues (`testkit`).
- Scripts de benchmark y medicion (`onw-experiments`).
- Build de OpenVINO para Linux (`linux-npukit`).
- Kit de exportacion y cuantizacion para Nemotron-Labs-Diffusion-3B.
- No incluye inferencia de texto, vision, tool calling ni capacidades de agente: es codigo de soporte, no un modelo.

## Casos de uso

- Replicar el pipeline de empaquetado de modelos onw: usar `onw-model-build` para generar paquetes `*-onw`, `*-nf4-onw` o `*-onw-kit` con cuantizacion NF4, GPTQ o REAP y publicarlos con su tarjeta.
- Despliegue de modelos en NPU de Intel: aplicar los parches de `npu-compiler` y `openvino-npu-plugin` para compilar y ejecutar modelos sobre las NPU de Lunar Lake o Panther Lake con OpenVINO.
- Conversion de modelos de imagen: emplear `onw-image` para convertir pesos a int8 o fp8 y empaquetarlos para la aplicacion onw-image.
- Conversion de modelos de musica: usar `onw-music` (`pack_model`, `pack_xl`) para preparar y subir paquetes de modelos de generacion musical.
- Test y diagnostico de estabilidad en NPU: ejecutar `testkit` para lanzar pruebas vigilando tiempo, memoria y cuelgues en hardware NPU.
- Benchmarking de rendimiento: reutilizar `onw-experiments` para medir latencia y consumo en distintas configuraciones de cuantizacion.
- Exportacion de modelos de difusion: adaptar `nemotron-diffusion` para exportar y cuantizar Nemotron-Labs-Diffusion-3B.
- Compilacion de OpenVINO en Linux: usar `linux-npukit` como receta de build con parches para entornos Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye scripts de benchmark (`onw-experiments`), pero no se aportan cifras de rendimiento.

## Requisitos de hardware

- No aplica VRAM de inferencia de un modelo concreto: el repositorio no distribuye pesos.
- Hardware objetivo: NPU de Intel de las generaciones Lunar Lake y Panther Lake (se mencionan maquinas de test para ambas), con OpenVINO como runtime.
- CPU: se incluye `ink_cpu` (`ink_cpu.dll` en Windows, `libink_cpu.so` en Linux) para calculo en CPU.
- No se especifican GPU recomendadas ni requisitos minimos de memoria.
- Opciones de despliegue: OpenVINO con plugin NPU (con parches propios) y la suite de aplicaciones onw; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Al tratarse de un repositorio de codigo fuente y no de un modelo, no hay modelos comparables en la misma categoria. Como referencia de ecosistema, se relaciona con OpenVINO (openvinotoolkit/openvino) y su plugin NPU, sobre los que aplica parches, y con los repositorios hermanos del propio autor: `ryugyosoft/onw`, onw-music y onw-image.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni configuracion de inferencia; no puede usarse para generar texto, imagenes o audio por si mismo.
- Los scripts incluyen rutas absolutas y nombres de maquina del entorno del autor (`%USERPROFILE%\r30`, `~/r30`); hay que adaptarlos antes de ejecutarlos.
- Parte del codigo (`recovered-scratch`, `nemotron-diffusion`, `linux-npukit`) fue reconstruido desde registros de trabajo y varios scripts quedaron incompletos, segun `RECOVERED_1207.md`.
- Depende de parches propios sobre `npu_compiler` y el plugin NPU de OpenVINO; la compatibilidad con versiones futuras de OpenVINO no esta garantizada.
- El hardware objetivo es especifico (NPU de Intel Lunar Lake y Panther Lake); no hay soporte declarado para otras aceleradoras.
- Licencia Apache 2.0, permisiva para uso comercial, tanto en el codigo propio como en los parches (que heredan la licencia Apache 2.0 de los proyectos originales).
- No hay informacion sobre idiomas, sesgos ni alucinacion porque no hay modelo; esas advertencias no aplican.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline; su madurez y mantenimiento son inciertos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onw-src
- Aplicacion onw: https://huggingface.co/ryugyosoft/onw
- Referencia al cambio en el plugin NPU de OpenVINO: https://github.com/openvinotoolkit/openvino/pull/39007 (citado en la model card como openvinotoolkit/openvino#39007)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.

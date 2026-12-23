# oaica/oaica-engine-windows

## Resumen

OAICA engine para Windows es el binario de inferencia CUDA (`oaica_server`) que sirve contenedores de modelo propietarios `.oqm` (Qwen3.5-MoE, Qwen4, KAT-Coder, entre otros) sobre Windows x64. Lo publica la organizacion `oaica`, comercializado por BizTransit Sdn Bhd (Kuala Lumpur, Malasia), y no es un modelo en si mismo sino un runtime de inferencia cerrado con licencia por leasing.

El repositorio contiene exclusivamente binarios: dos ejecutables (`oaica_server-sm_89.exe` y `oaica_server-sm_120.exe`) con 60 kernels CUDA cifrados dentro del binario, sin simbolos y sin posibilidad de override en tiempo de ejecucion de la URL de licencia. Los pesos de los modelos no residen aqui, sino en repositorios separados bajo `oaica/`, cifrados por extensiones y no cargables por llama.cpp, vLLM ni Transformers.

Su relevancia es acotada: se trata de un runtime propietario con verificacion de licencia obligatoria contra `license.oaica.com`, orientado a despliegues en GPU NVIDIA consumer y profesional (sm_89 y sm_120) en Windows. No hay informacion publica sobre arquitectura de los modelos servidos, parametros, contexto ni benchmarks en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (runtime de inferencia; los modelos servidos se etiquetan como MoE, sin detalle) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formatos propietarios `.oqm`, cifrados) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia propietaria OAICA con leasing) |
| Formato de pesos | `.oqm` (contenedor propietario cifrado); binarios `.exe` en el repo |
| Plataforma | Windows 10/11 x64, GPU NVIDIA con `nvcuda.dll` |
| Requisitos CUDA | CUDA Toolkit 13.x (NVRTC para kernels de Qwen4 / QSA / MTP) |
| Targets de GPU | sm_89 (RTX 40, L40, RTX 6000 Ada), sm_120 (RTX 50, PRO 6000) |
| Tamano del artefacto | 21 MB (`oaica-engine-windows-2026-12-15.zip`), repo de 0.0 GB |
| Checksum SHA-256 | `ccfa628bb8bcf6068a43be97080adc01523b9c76e8ad7476b69b666d3dd5a597` |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura de modelo, datos de entrenamiento, numero de tokens ni tecnicas de alineacion (RLHF/DPO) en la documentacion disponible. El repositorio solo describe el motor de inferencia.

Los detalles tecnicos del runtime que si aparecen son: compilacion de kernels en tiempo de ejecucion mediante NVRTC (requiere CUDA Toolkit 13.x, no basta el driver), 60 fuentes de kernel cifradas dentro del binario sin cuerpos `extern "C" __global__` en claro, binarios `dist` con simbolos eliminados, ausencia de bypass de desarrollo y ausencia de override en runtime de la URL de licencia o de la clave publica. La model card menciona QSA y MTP como componentes asociados a los kernels de Qwen4, sin mas detalle tecnico.

## Capacidades

- Inferencia de modelos etiquetados como MoE servidos en contenedores `.oqm` (Qwen3.5-MoE, Qwen4, KAT-Coder, segun la model card).
- Verificacion de licencia mediante leasing contra `license.oaica.com`, con prueba de activacion en vivo (`oaica-engine --diag`).
- Seleccion automatica del build CUDA segun `nvidia-smi` (sm_89 o sm_120).
- Interfaz de chat local incluida (`scripts/local/webui`), con Python 3 opcional.
- Instalacion mediante script PowerShell con verificacion de checksum.
- No hay informacion disponible sobre tool calling, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento.

## Casos de uso

- Despliegue de modelos Qwen3.5-MoE o Qwen4 en estaciones de trabajo Windows con RTX 40/50: el instalador detecta la arquitectura de GPU y coloca el binario adecuado en `%LOCALAPPDATA%\OAICA Engine`, con `oaica-engine` en el PATH.
- Pruebas de integracion en entornos Windows corporativos: `oaica-engine --diag` imprime build, device id, estado de licencia y una sonda de lease en vivo, util para validar que la activacion funciona antes de pasar a produccion.
- Chat local con interfaz web incluida: el paquete trae `scripts/local/webui` y un script `run_windows.ps1`, lo que permite levantar una UI de chat sin escribir codigo adicional.
- Evaluacion de modelos propietarios cifrados: al no ser cargables por llama.cpp, vLLM ni Transformers, este runtime es la unica via para ejecutar los contenedores `.oqm` distribuidos bajo `oaica/`.
- Escenarios con requisito de control de licencia: el motor exige un lease valido en cada arranque, lo que encaja en despliegues donde se necesita trazabilidad de uso por clave.
- Automatizacion de instalacion en flotas Windows: la instalacion en una linea (`irm https://oaica.com/engine/install.ps1 | iex`) verifica checksum, elige el build CUDA y solicita la clave de licencia, adecuada para aprovisionamiento repetible.
- Uso con KAT-Coder para tareas de generacion de codigo: la model card lista KAT-Coder entre los modelos servibles, aunque no se documentan capacidades concretas ni benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria con driver actual (`nvcuda.dll`); no hay soporte CPU ni AMD documentado.
- Targets compilados: sm_89 (RTX 40, L40, RTX 6000 Ada) y sm_120 (RTX 50, PRO 6000). Otras arquitecturas no estan cubiertas por los binarios publicados.
- CUDA Toolkit 13.x requerido para los kernels compilados con NVRTC (Qwen4 / QSA / MTP); el driver por si solo no es suficiente. El instalador copia `nvrtc64_*.dll` desde un CUDA Toolkit instalado.
- VRAM estimada: no disponible. Depende del modelo `.oqm` concreto, y no se publican tamanos de parametros ni cuantizaciones.
- Cabe en GPU consumer: si, en RTX 40 y RTX 50, segun los targets sm_89 y sm_120 declarados, siempre que el modelo `.oqm` cargado quepa en la VRAM disponible (dato no publicado).
- Opciones de despliegue: exclusivamente `oaica_server` en Windows x64. No hay soporte para vLLM, llama.cpp, Ollama ni TGI; los ficheros de modelo estan cifrados y no son cargables por esos runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se publican parametros, contexto ni rendimiento de los modelos servidos, y el runtime no es comparable con motores abiertos como llama.cpp o vLLM porque los contenedores `.oqm` estan cifrados y ligados a licencia.

| Aspecto | OAICA engine (Windows) | llama.cpp / vLLM / Ollama |
|---|---|---|
| Naturaleza | Runtime propietario con leasing | Runtimes abiertos |
| Formatos de peso | `.oqm` cifrado | GGUF, safetensors, etc. |
| Plataforma | Windows x64 + NVIDIA | Multiplataforma |
| Licencia | Propietaria (`other`) | MIT / Apache 2.0 (segun proyecto) |
| Verificacion de licencia | Obligatoria contra `license.oaica.com` | No aplica |

## Limitaciones y advertencias

- Runtime cerrado: 60 kernels CUDA cifrados en el binario, sin bypass de desarrollo ni override de la URL de licencia o de la clave publica en runtime.
- Dependencia critica de red: el motor solo arranca con un lease valido de `license.oaica.com`; una caida del servicio o un cambio de politica bloquea el despliegue.
- Sin portabilidad de modelos: los contenedores `.oqm` no son cargables por llama.cpp, vLLM ni Transformers, lo que impide migrar a infraestructura abierta.
- Plataforma restringida: solo Windows 10/11 x64 con GPU NVIDIA en sm_89 o sm_120; sin soporte Linux, CPU ni AMD documentado.
- Requisito de CUDA Toolkit 13.x ademas del driver, lo que anade una dependencia de instalacion no trivial en flotas.
- Ausencia total de datos publicados: sin parametros, contexto, idiomas, benchmarks ni cuantizaciones, no es posible evaluar calidad ni coste de inferencia antes de instalar.
- Licencia `other` sin texto publico en la informacion disponible: hay que revisar los terminos comerciales con el vendedor (BizTransit Sdn Bhd) antes de uso en produccion.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible, al no documentarse los modelos servidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion publica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oaica/oaica-engine-windows
- Pagina del motor: https://oaica.com/engine/
- Script de instalacion: https://oaica.com/engine/install.ps1
- Codigo fuente del motor: https://codez.sprapp.org/sprapp/oaica
- Contacto de soporte: oaica@oaica.com

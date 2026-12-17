# superlinked/sie-wheels

## Resumen

`superlinked/sie-wheels` no es un modelo de inteligencia artificial, sino un repositorio de distribucion de ruedas de Python (wheels) que el motor de inferencia Superlinked Inference Engine (SIE) fija por URL exacta y hash sha256. Contiene dos artefactos: una compilacion pregenerada de `flash-attention` 2.7.4 para torch 2.9 y CUDA 12.9, y un data wheel que empaqueta los ficheros sin modificar del modelo `cisco-ai/mini-bart-g2p` (un modelo BART-mini para conversion grafema-a-fonema) junto con su tokenizer y sus pesos en formato safetensors.

El objetivo del repositorio es desacoplar las builds de CI y de imagenes de contenedor de las descargas desde releases de GitHub, y permitir que un modelo se cargue desde un entorno instalado sin acceso a red. Los ficheros nunca se modifican tras su subida: los consumidores referencian una revision concreta (`/resolve/<commit>/<file>`), de modo que una subida posterior no puede alterar lo que instala un lockfile existente.

Es relevante para desarrolladores que despliegan pipelines de inferencia en entornos reproducibles y aislados, ya que proporciona artefactos con hash verificable y licencias upstream preservadas. El tamano del repositorio es de 0,4 GB y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de wheels de Python; incluye un data wheel con pesos de `cisco-ai/mini-bart-g2p`, arquitectura BART-mini) |
| Parametros totales | No disponible (no se especifican en la model card; el data wheel contiene `model.safetensors` de mini-bart-g2p) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Per-file (`license: other`, `license_name: per-file`): BSD 3-Clause para flash-attention; Apache 2.0 para cisco-ai/mini-bart-g2p |
| Formato de pesos | Wheel de Python (`.whl`); el data wheel incluye `model.safetensors`, config y tokenizer de mini-bart-g2p (sin exportacion ONNX) |
| Pipeline | No disponible |
| Tamano del repositorio | 0,4 GB |
| Fecha de creacion | 2026-11-08 |
| Ultima actualizacion | 2026-11-30 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido son dos wheels:

- `flash_attn-2.7.4+cu129torch2.9-cp312-cp312-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl`: copia sin modificar de un build upstream de `mjun0812/flash-attention-prebuild-wheels` v0.7.11 (publicado el 2026-01-17). Corresponde a flash-attention 2.7.4 compilado para torch 2.9 y CUDA 12.9, CPython 3.12, manylinux x86_64. sha256: `0a8f6219e61f8ff923cfd2cdad105d95a66106a6c9e754486d778c3a25e7707f`.
- `mini_bart_g2p_snapshot-1.0.0+0fbbf8c5-py3-none-any.whl`: data wheel de Python puro que empaqueta los ficheros sin modificar de `cisco-ai/mini-bart-g2p` en la revision `0fbbf8c590f9db920939a2bc4befbaac26eebc4c` (config, tokenizer y `model.safetensors`; no incluye la exportacion ONNX). El paquete de importacion `mini_bart_g2p_snapshot` expone `SNAPSHOT_DIR`, `REPO_ID` y `REVISION`. sha256: `1f24568899c541796c37c10b146994c6682073fd61384507e016fa8907408194`.

El proceso de incorporacion de nuevos wheels exige descargar el fichero upstream, registrar su sha256, empaquetar los ficheros sin cambios con su licencia en el caso de data wheels, subir todo en un unico commit junto con la tabla actualizada y referenciar la URL con el commit concreto para que el lockfile registre el hash.

## Capacidades

- Distribucion reproducible de wheels de Python con hash sha256 verificable.
- Carga de modelos desde un entorno instalado sin acceso a red (el data wheel expone `SNAPSHOT_DIR`, `REPO_ID` y `REVISION`).
- Inmutabilidad de ficheros: cada artefacto se referencia por revision concreta (`/resolve/<commit>/<file>`).
- Incluye un build funcional de flash-attention 2.7.4 para torch 2.9 y CUDA 12.9 en CPython 3.12 x86_64.
- Incluye los pesos, configuracion y tokenizer de `cisco-ai/mini-bart-g2p` (conversion grafema-a-fonema) listos para importar como paquete Python.
- No es un modelo generativo: no ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues propias.

## Casos de uso

- Builds de CI reproducibles: fijar la URL con commit y el sha256 en el lockfile para que las builds de integracion continua instalen exactamente los mismos wheels sin depender de descargas desde GitHub.
- Construccion de imagenes de contenedor sin red: copiar los wheels al contexto de build para que la imagen final no necesite acceso a internet durante la instalacion de dependencias.
- Despliegue aislado de SIE en entornos air-gapped: instalar el data wheel de mini-bart-g2p y cargar el modelo desde `SNAPSHOT_DIR` sin descargar pesos en tiempo de ejecucion.
- Conversion grafema-a-fonema en pipelines de sintesis de voz: usar los pesos de mini-bart-g2p empaquetados para normalizar texto a fonemas en un entorno controlado.
- Auditoria de cadena de suministro: verificar el sha256 de cada wheel frente al registrado en el lockfile para detectar alteraciones en dependencias.
- Reproduccion de entornos de investigacion: reconstruir un entorno exacto a partir de las revisiones referenciadas, garantizando que una subida posterior no cambie el resultado.
- Compilacion de flash-attention en entornos con CUDA 12.9 y torch 2.9: evitar compilar desde fuente usando el wheel pregenerado para CPython 3.12 x86_64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM para el repositorio en si: son wheels de Python y no un modelo desplegable.
- El wheel de flash-attention requiere CUDA 12.9, torch 2.9, CPython 3.12 y arquitectura x86_64 (manylinux 2_24 / 2_28).
- El data wheel de mini-bart-g2p es de Python puro (`py3-none-any`) y puede instalarse en cualquier plataforma; la inferencia con sus pesos requiere el runtime de SIE o un entorno compatible con safetensors.
- GPU recomendadas: no disponible (depende del modelo que consuma flash-attention; el repositorio no especifica hardware objetivo).
- Opciones de despliegue: instalacion via pip desde URL con commit y sha256; uso dentro de Superlinked Inference Engine (SIE); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA, por lo que no existen alternativas comparables en la misma categoria de modelo. Como referencia de su funcion, cumple un papel analogo a otros repositorios de wheels pregenerados (por ejemplo, `mjun0812/flash-attention-prebuild-wheels`), pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse como tal ni usarse para tareas de generacion, razonamiento o vision.
- La licencia es per-file (`license: other`): cada fichero conserva su licencia upstream (BSD 3-Clause para flash-attention, Apache 2.0 para cisco-ai/mini-bart-g2p). Es necesario revisar cada licencia antes de uso comercial.
- Los ficheros son inmutables tras la subida; cualquier correccion requiere un nuevo fichero y una nueva referencia, no una sobrescritura.
- El data wheel de mini-bart-g2p no incluye la exportacion ONNX, solo config, tokenizer y `model.safetensors`.
- El wheel de flash-attention esta restringido a CPython 3.12, torch 2.9, CUDA 12.9 y x86_64; no es portable a otras versiones o arquitecturas.
- No se especifican idiomas, contexto ni parametros del modelo empaquetado en la model card; esos datos deben consultarse en la ficha de `cisco-ai/mini-bart-g2p`.
- El repositorio no registra descargas ni likes, y no se documenta soporte ni mantenimiento fuera del propio flujo de SIE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superlinked/sie-wheels
- Licencia del repositorio: https://huggingface.co/superlinked/sie-wheels#license
- Superlinked Inference Engine (SIE): https://github.com/superlinked/sie
- Upstream de flash-attention: https://github.com/Dao-AILab/flash-attention
- Builds pregenerados de flash-attention: https://github.com/mjun0812/flash-attention-prebuild-wheels/releases/tag/v0.7.11
- Modelo mini-bart-g2p: https://huggingface.co/cisco-ai/mini-bart-g2p

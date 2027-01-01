# podic/TinyTranslate

## Resumen

TinyTranslate es un modelo de traducción automática orientado a inferencia en dispositivo ("on-device"), distribuido de forma no oficial en Hugging Face por el usuario podic como espejo del proyecto original de dkaraush. El paquete incluye archivos de modelo empaquetados (`.ttpack.gz`) con un manifiesto de verificación (tamaño y SHA-256), pensados para funcionar en modo offline sin depender de servicios en la nube.

La versión replicada (revisión upstream `385028ebbfdd89afac2a5985a9480b6a6f484189`) cubre 82 idiomas y se distribuye con licencia Apache 2.0. La model card no ofrece datos sobre arquitectura, número de parámetros, contexto ni metodología de entrenamiento; el repositorio ocupa 1.5 GB en total, lo que sugiere un modelo compacto orientado a ejecución local.

Su relevancia radica en la combinación de licencia permisiva, soporte para decenas de idiomas y un formato de distribución modular que permite descargar únicamente los paquetes de idioma necesarios (por ejemplo, `core.ttpack.gz`, `en.ttpack.gz`, `zh.ttpack.gz`) en lugar del conjunto completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (ficheros `.ttpack.gz` empaquetados y comprimidos) |
| Idiomas soportados | 82 idiomas (según la revisión upstream `385028ebbfdd89afac2a5985a9480b6a6f484189`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ttpack.gz` (paquetes propios de TinyTranslate, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo: la model card únicamente indica el pipeline de traducción, la licencia y los archivos necesarios para cada dirección de traducción. No se especifican datos sobre tipo de red (transformer, encoder-decoder u otra), número de tokens de entrenamiento, composición del dataset ni uso de técnicas como RLHF o DPO.

La organización de los ficheros sugiere una separación por componentes funcionales: un paquete `core.ttpack.gz`, paquetes de idioma (`en.ttpack.gz`, `zh.ttpack.gz`), y variantes de entrada y salida (`_in` y `_out`) para la dirección de traducción. Para inglés a chino se requieren `core.ttpack.gz`, `en.ttpack.gz`, `en_in.ttpack.gz`, `zh.ttpack.gz` y `zh_out.ttpack.gz`; para la dirección inversa se añaden `zh_in.ttpack.gz` y `en_out.ttpack.gz`. Cada fichero comprimido puede verificarse contra su longitud en bytes y su SHA-256 en `manifest.json`; el campo `git` del manifiesto corresponde al blob ID de Git upstream. El runtime y el código de referencia están en el repositorio original, no en este espejo.

## Capacidades

- Traducción automática entre 82 idiomas, con soporte de dirección bidireccional mediante paquetes `_in` y `_out` por idioma.
- Ejecución en dispositivo y en modo offline, sin necesidad de conexión a servicios externos.
- Distribución modular: descarga selectiva de los paquetes de idioma requeridos en lugar del conjunto completo.
- Verificación de integridad de los ficheros mediante longitud en bytes y SHA-256 desde `manifest.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción de documentos confidenciales en local: el modelo puede traducir textos que no deben salir del dispositivo, al no depender de APIs externas.
- Traducción offline en dispositivos sin conectividad: útil en instalaciones con red restringida o en aplicaciones de campo, gracias a la distribución de paquetes por idioma.
- Integración en aplicaciones de escritorio o embebidas: la modularidad de `.ttpack.gz` permite incluir únicamente los idiomas necesarios y reducir el tamaño de la instalación.
- Traducción en masa por lotes de contenido propio: al ejecutarse en local no hay coste por llamada ni límite de cuota de un proveedor externo.
- Comunicación multilingüe en entornos internos: las 82 lenguas cubiertas permiten atender usuarios de distintos idiomas con un único runtime.
- Verificación y despliegue seguro de artefactos: el flujo documentado de comprobación de SHA-256 y longitud en `manifest.json` permite desplegar el modelo con control de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 1.5 GB en disco; el espacio de almacenamiento necesario depende de los paquetes de idioma descargados.
- No se especifica VRAM recomendada ni tamaño de cuantización; no disponible.
- No se indica si el modelo cabe en GPU de consumo (RTX 4090, RTX 3090, etc.); no disponible.
- Opciones de despliegue: el runtime propio del upstream (`github.com/dkaraush/tinytranslate`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Es un espejo no oficial: podic distribuye los ficheros sin modificar, pero el mantenimiento y las actualizaciones dependen del proyecto upstream de dkaraush.
- La model card no incluye arquitectura, número de parámetros, contexto ni datos de entrenamiento, lo que impide evaluar calidad, sesgos o capacidad de generalización con rigor.
- No se reportan benchmarks; el rendimiento de traducción por idioma es desconocido.
- La lista de idiomas soportados (82) proviene de la revisión upstream indicada, no de la documentación del espejo; no hay tabla de pares de idiomas ni calidad por idioma.
- Riesgo de alucinación y errores de traducción no cuantificado para la pipeline de traducción.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; el fichero `LICENSE` original se incluye en el repositorio.
- En producción conviene verificar cada `.ttpack.gz` contra SHA-256 y longitud del `manifest.json` antes de descomprimir.

## Enlaces

- Hugging Face: https://huggingface.co/podic/TinyTranslate
- Repositorio upstream (dkaraush/tinytranslate, revisión referenciada): https://github.com/dkaraush/tinytranslate/tree/385028ebbfdd89afac2a5985a9480b6a6f484189
- Manifiesto de verificación (en el repositorio de Hugging Face): `manifest.json`
- Licencia original (en el repositorio de Hugging Face): `LICENSE`

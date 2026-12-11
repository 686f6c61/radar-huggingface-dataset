# tooltd/Qwen4-35B-A3B-GGUF-output-weight-fix

## Resumen

Este repositorio no contiene un modelo completo, sino un parche de pesos: un unico tensor `output.weight` (la cabeza LM) extraido del GGUF `root4k/Qwen4-35B-A3B-Multilingual-Fix-Q4_K_XL-GGUF`, que a su vez deriva del modelo base `unsloth/Qwen4-35B-A3B-GGUF` con la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`. El objetivo es permitir corregir la cabeza de salida de una distribucion GGUF de Qwen4-35B-A3B sin tener que descargar el fichero completo de 33,2 GiB.

El tensor se distribuye en formato crudo (`output.weight.bin`, 417.177.600 bytes, 397,85 MiB) en cuantizacion Q6_K, junto con scripts en Python de dependencia cero (`gguf_splice_tensor.py`, `gguf_lite.py`, `gguf_extract_tensor.py`) que permiten injertarlo en un GGUF destino mediante parcheo in situ o reescritura del fichero. Es relevante para quienes despliegan Qwen4-35B-A3B en llama.cpp y detectan degradacion en la generacion por una cabeza LM mal cuantizada en su distribucion concreta.

El modelo subyacente es un MoE de 35B parametros totales con 3B activos (de ahi el sufijo A3B), aunque la model card de este repositorio no documenta arquitectura, contexto ni datos de entrenamiento del modelo original. La licencia declarada es Apache-2.0, heredada de la cadena de derivacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deducido del nombre A3B); detalles no disponibles |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K para el tensor `output.weight`; el GGUF origen usa Q4_K_XL |
| Idiomas soportados | no disponible (el modelo base incluye un fix "Multilingual") |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tensor crudo `.bin` + scripts de injerto) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo Qwen4-35B-A3B mas alla de su condicion de MoE con 35B parametros totales y 3B activos. La cadena de derivacion es: `unsloth/Qwen4-35B-A3B-GGUF` como base, ajuste con la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` para producir `root4k/Qwen4-35B-A3B-Multilingual-Fix-Q4_K_XL-GGUF`, y de ahi la extraccion del tensor por `tooltd`.

El contenido tecnico real de este repositorio es el tensor `output.weight` con shape 248320 x 2048, tipo ggml Q6_K (id 14), 417.177.600 bytes, sha256 `19d8b8fd8b66a1fe40e7482ab4c8e410dd46df4b3f8c7c0ed63f91b111a102f9`, ubicado en el byte 23.421.975.680 del fichero original de 35.645.475.968 bytes. Los scripts permiten parchear in situ si el tipo coincide (Q6_K) o reescribir a un fichero nuevo si difiere, con verificacion de sha256, comprobacion de shape, copia de seguridad del header (`*.header.bak`) y verificacion posterior. El autor declara 22/22 tests superados y una escritura end-to-end de 397,85 MiB en 3,9 segundos sobre un fichero de 35,6 GB.

## Capacidades

- No aplica como modelo autonomo: el repositorio distribuye un unico tensor, no un modelo ejecutable por si mismo.
- Permite corregir la cabeza LM de una distribucion GGUF de Qwen4-35B-A3B para restaurar la calidad de generacion de texto.
- Injerto de tensores GGUF con validacion criptografica (sha256) y estructural (shape, tipo ggml).
- Extraccion selectiva de tensores individuales desde GGUF remotos en Hugging Face mediante HTTP Range, sin descargar el fichero completo.
- Herramientas en Python 3.8+ sin dependencias externas (stdlib puro) para manipulacion de headers GGUF.
- Las capacidades del modelo subyacente (razonamiento, codigo, multilingue, tool calling) no estan documentadas en la informacion disponible.

## Casos de uso

- Correccion de una distribucion GGUF defectuosa: si un GGUF de Qwen4-35B-A3B produce salidas degradadas por una cabeza LM mal cuantizada, se injerta este `output.weight` Q6_K con `gguf_splice_tensor.py` para restaurar la calidad sin re-descargar 33,2 GiB.
- Auditoria de tensores en produccion: usar `gguf_extract_tensor.py` para aislar y verificar un tensor concreto de un GGUF alojado en Hugging Face, comparando su sha256 con el esperado.
- Pipeline de cuantizacion reproducible: integrar el injerto en un script de CI que, tras cuantizar, sustituya la cabeza LM por la version Q6_K de referencia y valide el resultado byte a byte.
- Distribucion de parches ligeros: publicar correcciones de un solo tensor (menos de 400 MiB) en lugar de re-subir modelos completos de decenas de GiB, reduciendo coste de almacenamiento y ancho de banda.
- Reparacion de ficheros en entornos sin internet: los cuatro ficheros necesarios (dos scripts, `.bin` y `.json`) permiten el injerto offline con solo Python 3.8+.
- Formacion tecnica sobre el formato GGUF: los scripts `gguf_lite.py` sirven como referencia didactica para leer y escribir headers GGUF con stdlib pura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de la herramienta de injerto: 22/22 tests superados, escritura de 397,85 MiB en 3,9 segundos y verificacion de dequantizacion sobre 8 bloques Q6_K (media aproximada 0, maximo 0,117, sin NaN).

## Requisitos de hardware

- El repositorio en si ocupa 0,4 GB y no requiere GPU: el injerto es una operacion de E/S de disco.
- Espacio en disco: al menos el tamano del GGUF destino (33,2 GiB para Q4_K_XL) mas margen para la copia de seguridad del header y, si se reescribe, un fichero adicional del mismo tamano.
- Para ejecutar el modelo subyacente Qwen4-35B-A3B en Q4_K_XL se necesita hardware capaz de alojar un GGUF de aproximadamente 33 GiB; no se dispone de cifras oficiales de VRAM en la informacion proporcionada.
- Opciones de despliegue del modelo resultante: llama.cpp (declarado como libreria del repositorio); otras opciones no disponibles.
- Latencia y throughput del modelo: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones completas que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo: no puede cargarse ni ejecutarse por si solo; es exclusivamente un parche de un tensor.
- El injerto solo es valido para GGUF cuyo tensor `output.weight` tenga shape 248320 x 2048; el script bloquea shapes divergentes, pero conviene verificar la compatibilidad con la distribucion destino antes de parchear.
- Si el tipo ggml del destino no es Q6_K, el parcheo in situ no es posible y debe generarse un fichero nuevo, duplicando el uso de disco.
- La cadena de derivacion (base unsloth, LoRA de terceros, cuantizacion Q4_K_XL) no esta verificada de forma independiente en la informacion disponible.
- Riesgo de alucinacion, sesgos y limitaciones linguisticas del modelo subyacente: no documentados en la informacion disponible.
- Licencia Apache-2.0 declarada, lo que en principio permite uso comercial, pero debe confirmarse la compatibilidad de toda la cadena de derivacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tooltd/Qwen4-35B-A3B-GGUF-output-weight-fix
- Modelo base del parche: https://huggingface.co/root4k/Qwen4-35B-A3B-Multilingual-Fix-Q4_K_XL-GGUF
- GGUF original de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

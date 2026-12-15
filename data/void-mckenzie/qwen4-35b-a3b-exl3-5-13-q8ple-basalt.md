# void-mckenzie/Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt es un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B de Qwen, cuantizado por turboderp en EXL3 a 5.13 bits por peso (rama `5.13bpw_h6_ng8`) y convertido por void-mckenzie para el motor de inferencia Basalt. Es un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun la nomenclatura A3B del nombre.

El pack combina los expertos EXL3 de 5.13 bits copiados byte a byte del checkpoint de turboderp con el resto de secciones (tabla PLE Q8_0, tokenizer, protocolo de chat, drafter DFlash 2, torre de vision y metadatos) heredadas del pack de 6.08 bits del mismo autor. El resultado son 44,8 GiB de fichero con una tabla PLE de 20,3 GiB en Q8_0.

Su relevancia radica en permitir ejecutar un MoE de 35B en hardware consumer o de gama media mediante cuantizacion agresiva a 5.13 bpw y decodificacion especulativa con DFlash 2, manteniendo un contexto maximo configurable de hasta 256.000 tokens con KV cache en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformador con hyper-connections |
| Parametros totales | 35.000 millones (segun nomenclatura 35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | hasta 256.000 tokens (configurado con `--max-context 256000`) |
| Tipos de cuantizacion | EXL3 5.13 bpw (expertos, tipo 172); Q6_K (tensores densos); Q8_0 (embeddings de token y tabla PLE); `hc8` (hyper-connections) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Qwen con 35.000 millones de parametros totales y unos 3.000 millones activos por token. En el pack Basalt, los expertos se almacenan en formato EXL3 tipo 172: trellises `mul1` con `suh`/`svh` en fp16, con gate, up y down al mix de 5.13 bpw del checkpoint. Los tensores densos, de shared-expert, de hyper-connection (`hc8`), de head y de embedding se heredan byte a byte del pack de 6.08 bits: bloques Q6_K para los densos, Q8_0 para el embedding de token y `hc8` para las hyper-connections.

El empaquetado incorpora una tabla PLE (n-gram) en Q8_0 de 20,3 GiB copiada del pack base de 6.08 bits. La tabla `ng8` propia del checkpoint de turboderp tiene filas de 128 valores donde el motor espera 160, por lo que no se utiliza. La decodificacion especulativa se realiza con DFlash 2, el drafter por defecto del motor Basalt; este pack no incluye drafter MTP. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas del modelo original).
- Soporte de vision mediante la torre de vision incluida en el pack.
- Soporte de tool calling y function calling (heredado del modelo base, segun la nomenclatura Qwen4).
- Razonamiento multi-paso y uso en agentes (heredado del modelo base).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa con DFlash 2 para acelerar la generacion.
- Contexto extendido de hasta 256.000 tokens con KV cache en int8.
- Tabla PLE (n-gram) para lookups de tokens frecuentes con opcion de streaming desde fichero o carga en RAM.

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse en una estacion de trabajo con GPU consumer gracias a los 5.13 bpw de los expertos y la decodificacion especulativa DFlash 2, gestionando contextos de repositorio completos con la ventana de hasta 256.000 tokens.
- Atencion al cliente automatizada: la ventana de contexto de 256.000 tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia, con KV cache int8 para reducir el consumo de VRAM.
- Analisis de documentos largos con vision: la torre de vision incluida permite procesar imagenes junto con texto, util para extraccion de datos de facturas, formularios o capturas.
- Despliegue en servidor con Basalt: `basalt serve --model ... --kv int8 --max-context 256000` ofrece un servidor de inferencia con decodificacion especulativa integrada, adecuado para entornos de produccion con GPU de gama media.
- Offloading en hardware limitado: en tarjetas pequenas, la mayoria de expertos residen en RAM del sistema y la tabla PLE se transmite desde fichero o desde RAM con `--ple-io ram` (unos 20,3 GiB), lo que permite ejecutar el modelo con menos VRAM a costa de latencia.
- Pipelines de agentes y tool calling: el modelo base Qwen4 soporta function calling, lo que permite integrarlo en flujos de automatizacion con llamadas a herramientas externas.
- Experimentacion e investigacion: el pack sirve como referencia para evaluar cuantizacion EXL3 a 5.13 bpw frente a 6.08 bpw en el mismo motor, comparando calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero completo ocupa 44,8 GiB (48.122.754.776 bytes). Con offloading de expertos a RAM del sistema, la VRAM necesaria se reduce a la parte activa del MoE mas la KV cache; no se especifica una cifra exacta en la informacion disponible.
- La tabla PLE Q8_0 ocupa 20,3 GiB y puede residir en fichero (streaming) o en RAM con `--ple-io ram`.
- GPU recomendadas: no disponible en la informacion proporcionada. El pack esta disenado para ejecutarse en tarjetas pequenas con offloading de expertos a RAM.
- Cabe en consumer GPU: si, con offloading de expertos a RAM del sistema segun la model card ("on smaller cards most experts live in system RAM"). No se especifican modelos concretos.
- Opciones de despliegue: motor Basalt (version 0.7.2 o superior), con `basalt serve --model ... --kv int8 --max-context 256000`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt | 35B totales, ~3B activos | hasta 256.000 | EXL3 5.13 bpw + Q6_K + Q8_0 | Apache-2.0 | `.basalt` |
| Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt | 35B totales, ~3B activos | hasta 256.000 | EXL3 6.08 bpw + Q6_K + Q8_0 | Apache-2.0 | `.basalt` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | pesos originales | Apache-2.0 | no disponible |
| turboderp/Qwen4-35B-A3B-exl3 (5.13bpw_h6_ng8) | 35B totales, ~3B activos | no disponible | EXL3 5.13 bpw | Apache-2.0 | checkpoint EXL3 |

La diferencia principal frente al pack de 6.08 bits es la cuantizacion de los expertos: 5.13 bpw frente a 6.08 bpw, con el resto de secciones identicas. Frente al checkpoint de turboderp, este pack anade la tabla PLE Q8_0, el drafter DFlash 2, la torre de vision y el tokenizer en un unico fichero `.basalt`.

## Limitaciones y advertencias

- Formato propietario `.basalt`: solo es utilizable con el motor Basalt 0.7.2 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Cuantizacion agresiva a 5.13 bpw en los expertos: puede degradar la calidad frente al modelo base o al pack de 6.08 bits; no hay benchmarks publicados que cuantifiquen la perdida.
- Sin drafter MTP: la decodificacion especulativa depende exclusivamente de DFlash 2; la opcion `--drafter mtp` no aplica.
- La tabla `ng8` del checkpoint original no se utiliza porque sus filas tienen 128 valores frente a los 160 que espera el motor; no debe descargarse.
- En tarjetas pequenas, el offloading de expertos a RAM del sistema incrementa la latencia; el uso de `--ple-io ram` requiere unos 20,3 GiB adicionales de RAM.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son los heredados del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingue.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse la atribucion a Qwen y a los autores de las cuantizaciones intermedias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion comunitaria del pack.

## Enlaces

- Hugging Face: https://huggingface.co/void-mckenzie/Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint EXL3 de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Pack base 6.08 Q8PLE: https://huggingface.co/void-mckenzie/Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt

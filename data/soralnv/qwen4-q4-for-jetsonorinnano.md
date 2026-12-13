# SORALNV/Qwen4-Q4-for-JetsonOrinNano

## Resumen

Qwen4-Q4-for-JetsonOrinNano es un paquete de pesos reempaquetados y recuantizados a partir del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. Lo publica el usuario SORALNV (repositorio SORALNV) y no se trata de un modelo entrenado desde cero, sino de una derivacion de inferencia optimizada para un motor propietario llamado orin-qwen4, disenado para ejecutarse en una Jetson Orin Nano Super de 8 GB de memoria unificada.

El problema que aborda es concreto: ejecutar un MoE de 35B en un dispositivo de borde con 8 GB de RAM, algo inviable con llama.cpp estandar (que obtiene 1,2-1,4 tok/s en decodificacion segun las mediciones del autor). El paquete incluye unicamente los pesos densos (cabecera de salida y capas densas) en formato `.orin_dense`; los pesos de los expertos no se incluyen y deben regenerarse desde el GGUF oficial Q4_K_M con la herramienta `orin-pack` del propio motor. El repositorio ocupa 3,1 GB y contiene dos variantes: `q4_compact` (cabecera Q6_K, 1,5 GB) y `q4_compact_h4` (cabecera recuantizada a Q4_K, 1,4 GB).

La relevancia es acotada pero clara para el nicho de IA en el borde: demuestra que con un motor especializado y un reempaquetado cuidadoso de pesos se puede multiplicar por cinco el throughput de decodificacion respecto a llama.cpp en el mismo hardware, a costa de una degradacion medible de perplejidad de en torno al 2-3 % y de perder compatibilidad con el ecosistema llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | ~35.000 millones (modelo base); el repositorio solo contiene pesos densos |
| Parametros activos | ~3.000 millones (modelo base, segun denominacion A3B) |
| Longitud de contexto | 16.384 tokens (ventana configurada en el servidor de referencia) |
| Tipos de cuantizacion | Q4_K_M (base), Q4_K y Q6_K en pesos densos reempaquetados |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.orin_dense` (formato propietario del motor orin-qwen4); no compatible con GGUF directo ni con llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer con mezcla de expertos: de los aproximadamente 35.000 millones de parametros totales solo se activan unos 3.000 millones por token, lo que reduce el coste computacional de cada paso de inferencia a cambio de un mayor consumo de memoria para almacenar todos los expertos. El autor no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card oficial de Qwen4-35B-A3B, que no forma parte de la documentacion proporcionada.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en el formato y el motor. Los pesos densos se reempaquetan en el formato binario `.orin_dense` (cabecera de 44.952 bytes, dependiente del commit `a117809` del motor), y la recuantizacion de la cabecera de salida de Q6_K a Q4_K reduce su tamano de 417 a 286 MB y el coste de decodificacion en unos 2,6 ms por paso. La recuantizacion reutiliza una portacion de las funciones `quantize_row_q4_K_ref` y `make_qkx2_quants` de llama.cpp (MIT) en el fichero `orin_q6toq4.hpp`. Los pesos de los expertos se regeneran desde el GGUF oficial con `orin-pack` y se enlazan simbolicamente desde el pack comun, de modo que ambas variantes densas comparten el mismo fichero de expertos.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad multilingue limitada a japones e ingles segun las etiquetas del repositorio.
- Recuperacion de informacion en contexto largo: el autor reporta un 100 % de acierto en la prueba NIAH (needle in a haystack) a 15.000 tokens en todas las variantes y longitudes evaluadas.
- Ejecucion en dispositivo de borde con memoria unificada de 8 GB, gracias al motor orin-qwen4 y a la comparticion de expertos entre variantes.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documenta soporte de decodificacion especulativa ni atencion lineal.

## Casos de uso

- Inferencia de un MoE de 35B en una Jetson Orin Nano Super de 8 GB: el paquete y el motor orin-qwen4 permiten ejecutar el modelo alli donde llama.cpp estandar solo alcanza 1,2-1,4 tok/s de decodificacion, subiendo a 4,5-10,5 tok/s con las variantes compactas.
- Asistentes conversacionales en japones o ingles en dispositivos embebidos: la ventana de 16.384 tokens y el 100 % en NIAH a 15k permiten mantener dialogos multi-turno con historial extenso sin perder informacion relevante.
- Procesamiento de documentos largos en el borde: resumenes o extraccion de datos de contratos, manuales o informes de hasta 15.000 tokens en un equipo de bajo consumo, sin enviar el contenido a la nube.
- Prototipado de aplicaciones de IA en robotica o vehiculos: el modelo cabe en la memoria unificada de la Jetson y se sirve por HTTP en el puerto 8082 mediante `start-server.sh`, lo que facilita integrarlo en pipelines locales.
- Evaluacion comparativa de motores de inferencia: las mediciones de prefill, decode y NIAH del autor sirven como referencia para medir el impacto de reempaquetados y recuantizaciones en hardware de borde.
- Investigacion sobre cuantizacion de MoE: las tablas de PPL y de coincidencia greedy top-1 frente a llama.cpp (93,7 % con `q4km`, 86,9 % con `q4_compact`) permiten estudiar el compromiso entre velocidad y fidelidad en cabeceras de salida recuantizadas.
- Despliegue aislado y sin conectividad: al ejecutarse integramente en local con pesos Apache 2.0, encaja en escenarios con requisitos de privacidad o de operacion offline.

## Benchmarks y rendimiento

Mediciones del autor en Jetson Orin Nano Super de 8 GB con ventana de 16.384 tokens y `jetson_clocks` fijado:

| Motor / variante | Prefill | Decode | NIAH a 15k (tiempo total) |
|---|---:|---:|---:|
| llama.cpp estandar (CUDA 1.1.1, expertos en CPU, KV q8_0) | 12-18 tok/s | 1,2-1,4 tok/s | 191 s |
| orin-qwen4 `q4km` (reempaquetado sin perdida) | 36-39 tok/s | 6,0-8,0 tok/s | 57 s |
| orin-qwen4 `q4_compact` | 41-43 tok/s | 4,5-10,5 tok/s | 56,5 s |
| orin-qwen4 `q4_compact_h4` | igual que `q4_compact` | +~1 tok/s (cabecera 6,58 -> 4,00 ms/paso) | igual que `q4_compact` |

Calidad frente a llama.cpp de referencia a 16K (PPL y coincidencia greedy top-1):

| Variante | PPL | Frente a llama.cpp |
|---|---:|---:|
| llama.cpp (referencia) | 7,026 | — |
| `q4km` | 6,98-7,11 | ~93,7 % de coincidencia greedy |
| `q4_compact` | 7,195-7,254 | ~86,9 % de coincidencia greedy |
| `q4_compact_h4` | 7,28-7,37 | +0,7-1 % respecto a `q4_compact` |

La degradacion de PPL es de aproximadamente +2 % para `q4_compact` y +3 % para `q4_compact_h4`. La varianza entre ejecuciones es de +-0,03-0,08. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo completo en Q4_K_M ocupa mas de lo que cabe holgadamente en 8 GB; el motor mantiene los expertos fuera de la memoria rapida y los regenera con `orin-pack`, mientras los pesos densos ocupan 1,4-1,5 GB en disco.
- GPU/dispositivo objetivo: Jetson Orin Nano Super de 8 GB (memoria unificada), unico hardware para el que el autor publica mediciones.
- No se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU de escritorio o servidor.
- Despliegue: exclusivamente mediante el motor orin-qwen4 / orin-server (compilacion con `make`, arranque con `MODEL=q4_compact_h4 bash bin/start-server.sh`, contexto 16.384, puerto 8082). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 41-43 tok/s y decode de 4,5-10,5 tok/s en `q4_compact`; 191 s de tiempo total en NIAH a 15k frente a los 57 s del motor especializado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Q4-for-JetsonOrinNano (este) | ~35B totales, ~3B activos | 16.384 | Apache 2.0 | `.orin_dense`, motor orin-qwen4 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (GGUF oficial Q4_K_M) | ~35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF, llama.cpp | Oficial |
| llama.cpp estandar sobre el mismo GGUF | ~35B totales, ~3B activos | 16.384 en la prueba | MIT (motor) | GGUF | Amplia |

La comparacion con otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B con ~3B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las mediciones proceden de una unica configuracion (Orin Nano Super de 8 GB con `jetson_clocks` fijado); en otros dispositivos el comportamiento de la cache de expertos cambia y la velocidad de decodificacion puede variar mucho.
- El formato `.orin_dense` depende del diseno interno del motor (cabecera de 44.952 bytes, commit `a117809`); cualquier actualizacion del motor puede invalidar los ficheros.
- No es legible por llama.cpp: requiere el motor propietario orin-qwen4 / orin-server, lo que limita la portabilidad y ata el despliegue a un unico proyecto.
- Los pesos de los expertos no se incluyen en el repositorio; hay que regenerarlos desde el GGUF oficial de tres fragmentos con `orin-pack`, un paso adicional y propenso a errores de configuracion.
- Degradacion de calidad medible: +2 % de PPL en `q4_compact` y +3 % en `q4_compact_h4`, con coincidencia greedy top-1 del 86,9 % y 93,7 % respectivamente frente a llama.cpp.
- Idiomas limitados a japones e ingles; no se documenta soporte de castellano.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas; al ser una derivacion de un modelo base, hereda los del original, no descritos aqui.
- Repositorio sin descargas ni likes en el momento de la consulta y con un unico autor, lo que reduce la validacion externa de las cifras publicadas.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor y del formato propietario condiciona su explotacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SORALNV/Qwen4-Q4-for-JetsonOrinNano
- Motor orin-qwen4: https://github.com/sora/orin-qwen4
- Modelo base: Qwen4-35B-A3B (referenciado en la model card; sin URL directa en la informacion disponible)

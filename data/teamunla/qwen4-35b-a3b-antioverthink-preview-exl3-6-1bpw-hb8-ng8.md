# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-6.1bpw-hb8-ng8

## Resumen

Qwen4-35B-A3B-AntiOverthink-Preview-exl3-6.1bpw-hb8-ng8 es una conversion cuantizada en formato ExLlamaV3 (EXL3) a 6,1 bits por peso del modelo TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16, realizada por TeamUNLa (Comunidad de Sistemas de la UNLa). Se trata de un ajuste fino de tipo MoE orientado a reducir el exceso de razonamiento (overthinking) del modelo base Qwen4-35B-A3B, es decir, a evitar que el modelo alargue innecesariamente sus bloques de pensamiento (etiquetas think) y a obtener respuestas equivalentes o mejores con un coste de computo menor.

El modelo declara una arquitectura MoE con aproximadamente 35.000 millones de parametros totales, una cache de embeddings n-gram de unos 20.000 millones de parametros y unos 2.000 millones en cabezas MTP, con unos 3.000 millones de parametros activos por token. La cuantizacion EXL3 a 6,1 bpw (receta hb8-ng8) reduce el tamano del repositorio a 49,9 GB, lo que permite desplegarlo en equipos de consumo combinando VRAM y RAM del sistema.

Es relevante ahora porque combina tres tendencias: modelos MoE de gran tamano total y baja activacion, formatos de cuantizacion de alto rendimiento para GPU de consumo (EXL3/TabbyAPI) y ajustes de la comunidad para el control del razonamiento excesivo, un problema cada vez mas habitual en modelos con modo de pensamiento. Se trata, ademas, de una version preliminar (preview): el autor anuncia una v1.0 con mejoras de ajuste, plantilla de chat, cabezas MTP y un modelo borrador DFlash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en Qwen4 (etiqueta qwen4_moe), con cache de embeddings n-gram y cabezas MTP |
| Parametros totales | 14.492.688.000 segun metadatos del Hub (el autor declara 35B totales + 20B de embeddings n-gram + 2B MTP) |
| Parametros activos | Aproximadamente 3.000 millones por token (segun el autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 con asignacion no uniforme de bits por tensor; 6,1 bpw (receta hb8-ng8) |
| Idiomas soportados | Espanol, ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato ExLlamaV3 (EXL3); libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base, el autor anade una cache de embeddings n-gram de unos 20.000 millones de parametros, que se consulta en tiempo de ejecucion y puede transmitirse desde disco, y un bloque de cabezas MTP (multi-token prediction) de unos 2.000 millones de parametros. El ajuste AntiOverthink deriva del trabajo comunitario de harness-hub en Qwen4-35B-A3B-opencode-adapted-xhigh-preview, usado como punto de partida, y su objetivo es reducir la tendencia del modelo base a prolongar los bloques de pensamiento (etiquetas think).

La cuantizacion EXL3 de 6,1 bpw se realizo con ExLlamaV3 aplicando una asignacion no uniforme de bits por tensor (receta hb8-ng8) para preservar la capacidad de razonamiento con un tamano menor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a conversaciones de asistente.
- Modo de razonamiento con etiquetas think, con la duracion de los bloques de pensamiento reducida respecto al modelo base.
- Capacidades de razonamiento y resolucion de problemas heredadas del modelo base Qwen4-35B-A3B (listas para uso general, sin detalle de rendimiento en la model card).
- Soporte multilingue en espanol e ingles.
- Uso como agente local mediante servidor compatible con la API de OpenAI a traves de TabbyAPI, orientado al autor a asistentes en IDEs como VS Code.
- Generacion de codigo y llamadas a herramientas: no se especifica de forma explicita en la model card; el ajuste precedente (Qwen4-35B-A3B-opencode-adapted-xhigh-preview) sugiere capacidad para entornos de codificacion, pero no hay confirmacion de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia en IDE local: el ejecutor TabbyAPI expone una API compatible con OpenAI, de modo que el modelo puede actuar como agente de codigo dentro de VS Code u otros IDEs, con la ventaja de que el razonamiento acortado reduce la latencia percibida por el desarrollador.
- Inferencia en PC domestica: al combinarse una cuantizacion EXL3 de 6,1 bpw con la cache de embeddings n-gram en SSD, el modelo puede ejecutarse con 8 GB de VRAM minimos y unos 48 GB de memoria total, lo que lo hace viable en estaciones con GPU consumer.
- Chat conversacional en espanol e ingles: el ajuste AntiOverthink reduce los bloques de pensamiento innecesarios, adecuado para asistentes conversacionales en los que se prima la respuesta directa sobre la cadena de razonamiento larga.
- Prototipado de agentes de razonamiento: utiles para experimentos de razonamiento por pasos con menor coste de redaccion, especialmente como base para evaluaciones comparativas frente al modelo BF16 original.
- Generacion de texto tecnico y codigo en entornos locales: la combinacion MoE con ~3B activos por token permite rendimiento razonable en hardware de consumo frente a modelos densos de tamano equivalente.
- Investigacion sobre control de razonamiento: sirve como referencia para estudiar efectos del ajuste AntiOverthink en calidad y latencia frente al modelo base, dado que comparte la misma arquitectura y cuantizacion.
- Despliegue en equipos con GPU AMD: TabbyAPI soporta ROCm para GPUs RX 7000 y superiores, lo que amplia los escenarios de despliegue fuera del ecosistema CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima recomendada: 8 GB, repartiendo capas/expertos entre VRAM y RAM del sistema.
- Memoria total recomendada (VRAM + RAM): unos 48 GB.
- Tamano de descarga del repositorio: 49,9 GB.
- La cache de embeddings n-gram de unos 20B parametros debe residir en un SSD; los discos mecanicos no soportan la latencia de busqueda aleatoria en tiempo real.
- GPUs compatibles segun el autor: generaciones GeForce GTX 10 en adelante bajo CUDA, y ROCm para RX 7000 o superiores (RX 6800 y superiores no probadas). GPUs Intel no estan soportadas.
- No cabe en una consumer GPU de forma completa; la configuracion objetivo es offloading parcial a RAM.
- Opciones de despliegue: ExLlamaV3; servidor TabbyAPI compatible con API OpenAI. No se detallan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-6.1bpw-hb8-ng8 | 35B totales (metadatos Hub: 14,49B), ~3B activos | No disponible | Apache 2.0 | EXL3 (safetensors) | Sin benchmarks publicados | Hugging Face, 49 descargas |
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | 35B totales, ~3B activos | No disponible | Apache 2.0 | BF16 | Sin benchmarks publicados en la informacion disponible | Hugging Face (modelo base) |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview | No disponible | No disponible | No disponible | No disponible | Sin benchmarks publicados en la informacion disponible | Hugging Face (modelo de partida) |
| Qwen4-35B-A3B (modelo origen) | 35B totales, ~3B activos | No disponible | No disponible | No disponible | Sin benchmarks publicados en la informacion disponible | No disponible en la informacion proporcionada |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento o contexto con modelos de la competencia.

## Limitaciones y advertencias

- Es una version preliminar (preview); el autor anuncia cambios en el ajuste, la plantilla de chat, las cabezas MTP y un borrador DFlash para la v1.0, por lo que el comportamiento puede variar entre versiones.
- La cache de embeddings n-gram de 20B parametros requiere almacenamiento en SSD; sin ello, el rendimiento cae severamente o el modelo no es operativo en tiempo real.
- El modelo requiere offloading parcial a RAM (8 GB de VRAM minimos y ~48 GB de memoria total), lo que penaliza la latencia frente a un despliegue con toda la cache en VRAM.
- Solo se declaran idiomas espanol e ingles; no hay evidencia de calidad en otros idiomas.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad ni la magnitud de la reduccion de overthinking frente al modelo base.
- Riesgo de alucinacion inherente a modelos generativos: no se documentan evaluaciones de factualidad en la informacion disponible.
- No se documentan sesgos conocidos ni filtrados de seguridad; conviene tratarlo como modelo comunitario sin evaluaciones externas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta responsabilidades sobre datos de entrenamiento ni sobre el ajuste; conviene revisar el modelo base y la cadena de derivacion antes de uso en produccion.
- Compatibilidad de hardware limitada: GPUs Intel no soportadas; ROCm limitado a RX 7000 y superiores (probados no confirmados).
- El modelo no incluye, en esta release, el borrador DFlash dedicado, por lo que no se beneficia de decodificacion especulativa co-diseñada en esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-6.1bpw-hb8-ng8
- Modelo base (BF16): https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Indice de modelos de TeamUNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- Modelo de partida del ajuste: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI

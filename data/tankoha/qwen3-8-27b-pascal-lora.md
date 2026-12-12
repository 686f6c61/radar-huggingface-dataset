# Tankoha/qwen3.8-27b-pascal-lora

## Resumen

Tankoha/qwen3.8-27b-pascal-lora es un adaptador LoRA en formato GGUF para llama.cpp que ensena a Qwen3.8-27B a generar codigo en cinco dialectos de Pascal: Free Pascal en modo `objfpc`, Free Pascal en modo `delphi`, Unleashed Pascal (`{$mode unleashed}`), RemObjects Oxygene y Embarcadero Delphi (aproximado mediante FPC). No es un modelo completo, sino un adaptador de rango 16 que se aplica sobre la cuantizacion Q4_K_M del modelo base publicado por Ollama (`qwen3.8:27b`), bajo licencia Apache-2.0.

El adaptador fue entrenado con `tch-fpc`, un entrenador QLoRA escrito en Free Pascal sobre libtorch, y exportado con su herramienta `qlora_export`. El fichero resultante ocupa 158.363.872 bytes (unos 0,2 GB de repositorio) y contiene 208 adaptadores (416 tensores) con A y B en fp32, rank 16 y alpha 32.

Su relevancia es de nicho pero clara: mejora sustancialmente la generacion de codigo Pascal compilable y ejecutable en dialectos poco representados en los corpus de entrenamiento habituales. Segun la evaluacion del autor, la tasa de acierto pasa del 29 % al 50 % con modo thinking activado, con un coste de velocidad del 12,5 % respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA para transformer hibrido con atencion lineal y atencion completa (modelo base Qwen3.8-27B) |
| Parametros totales | 39.583.744 (adaptador); el modelo base Q4_K_M pesa 16.810.714.464 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion recomendada con `-c 131072`) |
| Tipos de cuantizacion | Adaptador en GGUF fp32 (A y B); modelo base en Q4_K_M |
| Idiomas soportados | en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA); base en GGUF Q4_K_M |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base con bloques de atencion lineal y bloques de atencion completa. Los objetivos del LoRA son `attn_qkv`, `attn_gate` y `ssm_out` en los bloques de atencion lineal, y `attn_q`, `attn_k`, `attn_v` y `attn_output` en los bloques de atencion completa. La cabeza de borrador MTP (`blk.64`) no se adapta, lo que explica la caida de aceptacion del borrador especulativo. El entrenamiento fue QLoRA sobre la base Q4_K_M, con computo en bf16, rank 16, alpha 32, learning rate 1e-4, warm-up de 50 pasos, batch efectivo de 2 y hasta 2.048 tokens por muestra, ejecutado en dos tarjetas AMD Radeon de 16 GB con ROCm.

Los datos provienen del dataset Tankoha/pascal-dialects-sft-v1, configuracion `v1`, con 5.147 muestras de entrenamiento y 272 de validacion. Cada muestra fue compilada y ejecutada con el compilador de su dialecto, y su salida comparada con la esperada. La perdida de validacion bajo de 0,2501 (base) a 0,1156 (adaptador). Una comprobacion posterior con `heaptrc` de FPC detecto que 444 de las 4.319 muestras compiladas con FPC no liberan toda la memoria que reservan, un defecto que se propago al adaptador.

## Capacidades

- Generacion de codigo en cinco dialectos de Pascal: Free Pascal `objfpc`, Free Pascal `delphi`, Unleashed Pascal, RemObjects Oxygene y Delphi aproximado con FPC.
- Razonamiento con modo thinking activable y desactivable, con rendimiento distinto en cada configuracion.
- Tool calling y function calling, siempre que se arranque `llama-server` con `--jinja`.
- Soporte de vision opcional mediante el proyector multimodal del modelo base (`--mmproj`).
- Capacidades multilingues heredadas del base, limitadas a en y ja segun la model card.
- Decodificacion especulativa MTP disponible, aunque con menor aceptacion que en el base por no haberse adaptado la cabeza de borrador.
- Contexto largo de hasta 131.072 tokens en la configuracion recomendada.

## Casos de uso

- Migracion de codebases Delphi a Free Pascal: el adaptador genera codigo en modo `delphi` de FPC con una tasa de acierto del 34 % sin thinking y del 37 % con thinking, util para producir borradores que un desarrollador revisa y compila.
- Modernizacion de proyectos Object Pascal legacy: la mejora en `objfpc` (de 24 a 29 aciertos sin thinking, de 34 a 38 con thinking sobre 80) permite asistir en la reescritura de unidades antiguas.
- Generacion de ejemplos para Unleashed Pascal: el salto mas grande del adaptador (de 22 a 46 con thinking sobre 80) lo hace adecuado para producir snippets de un dialecto con poca documentacion publica.
- Portabilidad a RemObjects Oxygene: con el base casi incapaz de producir codigo Oxygene correcto (3 de 80 con thinking) y el adaptador en 39 de 80, sirve para generar esqueletos de clases .NET en Oxygene que luego se revisan manualmente.
- Asistencia en entornos de CI para Pascal: integrado en `llama-server` con `--jinja`, puede generar y validar fragmentos compilables dentro de pipelines que ya usan FPC o Delphi.
- Documentacion y ejemplos de codigo para formacion: el adaptador produce programas cortos que compilan y ejecutan en la mayoria de los casos evaluados, aprovechables como material didactico previa revision de fugas de memoria.
- Analisis de codigo Pascal con contexto largo: con 131.072 tokens de ventana puede procesar unidades completas y responder preguntas sobre ellas, aunque el soporte linguistico se limita a en y ja.

## Benchmarks y rendimiento

Evaluacion sobre 320 prompts (80 por dialecto), separados del entrenamiento, con compilacion y ejecucion de las respuestas. "Aprobado" significa que la salida coincide con la esperada.

| Dialecto | Thinking on, base | Thinking on, adaptador | Thinking off, base | Thinking off, adaptador |
|---|---|---|---|---|
| objfpc | 34 | 38 | 24 | 29 |
| FPC `delphi` | 35 | 37 | 20 | 34 |
| Unleashed | 22 | 46 | 16 | 41 |
| Oxygene | 3 | 39 | 0 | 39 |
| **Total / 320** | **94 (29 %)** | **160 (50 %)** | **60 (19 %)** | **143 (45 %)** |
| Delphi (aproximado, / 80) | 27 | 42 | 23 | 41 |
| Comprobacion de tool-call / 20 | 20 | 20 | 20 | 19 |

Con thinking activado, 93 prompts pasaron de fallar a aprobar y 27 al contrario (test de signos, p < 0,0001). La regresion en Python medida con HumanEval (164 tareas x 2 semillas, thinking on) fue de 326/328 a 322/328 (0 subidas, 4 bajadas, p = 0,125, no significativa). La velocidad es 0,875 la del base, con aceptacion del borrador MTP de 0,795 a 0,689. La fidelidad del fichero LoRA en `llama-server` frente al forward del entrenador da una media de |delta log-prob| sobre el top 10 de 0,081, comparable a la diferencia entre frameworks sin adaptador (0,075).

## Requisitos de hardware

- El adaptador en si ocupa unos 158 MB; el coste real esta en el modelo base Q4_K_M de 16,8 GB.
- Configuracion probada por el autor: dos tarjetas de 16 GB con las 66 capas en GPU, contexto de 128k y el adaptador cargado.
- VRAM estimada: alrededor de 17-18 GB para base mas adaptador con contexto moderado; el contexto de 131k incrementa la memoria de la cache KV de forma notable.
- GPU recomendadas: dos GPU de 16 GB (AMD Radeon con ROCm en el entrenamiento), o una GPU unica de 24 GB o mas (RTX 4090, A100, H100) para margen con contexto largo.
- En consumer GPU: cabe en configuraciones de 24 GB, y en dos tarjetas de 16 GB con contexto de 128k segun el autor; en una sola tarjeta de 16 GB el contexto util sera mucho menor.
- Despliegue: `llama-server` de llama.cpp con `--lora`, `-ngl 99`, `--jinja`, `--spec-type draft-mtp --spec-draft-n-max 4` y opcionalmente `--mmproj`. Ollama 0.40.13 ya no permite crear modelos con adaptadores LoRA, por lo que hay que usar llama.cpp directamente.
- Throughput: 0,875 veces el del modelo base con decodificacion especulativa MTP activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-pascal-lora | 39,6 M (adaptador) + base 27B | 131.072 | LoRA para dialectos Pascal sobre Qwen3.8-27B | Apache-2.0 | Hugging Face, 75 descargas |
| Qwen3.8-27B base (Ollama `qwen3.8:27b`) | 27B | 131.072 | Modelo generalista con vision y tool calling | Apache-2.0 | Ollama, amplia difusion |
| Adaptadores LoRA de codigo genericos para llama.cpp | variable | depende del base | Ajuste general de codigo, sin especializacion en Pascal | variable | ecosistema llama.cpp |
| Modelos especializados en Pascal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de benchmarks de otros adaptadores especificos para Pascal que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Fugas de memoria: el adaptador genera programas Free Pascal que crean objetos y no los liberan. En Unleashed la tasa de respuestas correctas con fuga es de 8 de 87, frente a 1 de 38 en el base. En programas largos la frecuencia probablemente aumenta.
- El dataset de entrenamiento contiene fugas: 444 de 4.319 muestras compiladas con FPC no liberan toda la memoria (16 % en Unleashed, 9 % en Delphi y FPC `delphi`, 6 % en objfpc). Oxygene no se comprobo por ejecutarse en .NET.
- Regresion leve en Python: HumanEval baja de 326/328 a 322/328, no significativa estadisticamente pero observable.
- Perdida de velocidad del 12,5 % respecto al base por la menor aceptacion del borrador MTP, al no haberse adaptado la cabeza `blk.64`.
- Dependencia estricta de la base: solo se probo con la cuantizacion Q4_K_M de Ollama; otras cuantizaciones pueden funcionar pero no estan validadas.
- Idiomas limitados a en y ja segun la model card; el castellano no figura como soportado explicitamente.
- Tool calling requiere `--jinja`; sin esa opcion las llamadas a herramientas no funcionan.
- Ollama 0.40.13 no permite crear modelos con LoRA, lo que obliga a usar llama.cpp u otro frontend compatible.
- Riesgo de alucinacion en APIs y semantica de dialectos poco documentados, especialmente Oxygene, que no se valido con su compilador real.
- Uso comercial permitido por Apache-2.0, pero la calidad del codigo generado exige revision humana y comprobacion de fugas con `-gh` antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tankoha/qwen3.8-27b-pascal-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Tankoha/pascal-dialects-sft-v1
- Entrenador tch-fpc: https://github.com/tankoha/tch-fpc
- Modelo base en Ollama: `qwen3.8:27b` (repositorio de Ollama, no se proporciona URL directa en la informacion disponible)
- llama.cpp: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible

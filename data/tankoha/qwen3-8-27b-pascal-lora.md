# Tankoha/qwen3.8-27b-pascal-lora

## Resumen

`Tankoha/qwen3.8-27b-pascal-lora` es un adaptador LoRA en formato GGUF para el modelo base Qwen3.8-27B (distribuido por Ollama como `qwen3.8:27b`, licencia Apache-2.0). Lo desarrolla el usuario Tankoha y su objetivo es especializar el modelo en la generacion de codigo Pascal en cinco dialectos: Free Pascal en modo `objfpc`, Free Pascal en modo `delphi`, Unleashed Pascal (`{$mode unleashed}`), RemObjects Oxygene y Embarcadero Delphi (aproximado mediante FPC). El adaptador no modifica el modelo base: se carga junto a el en `llama-server` y solo afecta a determinadas capas de atencion.

La relevancia del proyecto es doble. Por un lado, demuestra un flujo completo de QLoRA sobre un modelo grande con hardware de consumo (dos tarjetas AMD Radeon de 16 GB con ROCm) usando un entrenador escrito en Free Pascal sobre libtorch, `tch-fpc`. Por otro, publica una evaluacion poco habitual en adaptadores de codigo: cada respuesta se compila y ejecuta con el compilador de su dialecto, de modo que la metrica mide codigo funcional y no solo similitud textual.

El adaptador tiene rango 16, alpha 32 (escala 2), 208 adaptadores (416 tensores) en fp32 y ocupa unos 158 MB. El modelo base declara 27B en el nombre comercial, aunque el autor no publica el recuento exacto de parametros del base en la informacion disponible; el repositorio del adaptador, con 39.583.744 parametros en safetensors, corresponde solo al adaptador, no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un transformer hibrido con bloques de atencion lineal y atencion completa, y cabeza MTP de decodificacion especulativa (modelo base Qwen3.8-27B) |
| Parametros totales | Adaptador: 39.583.744 parametros (208 adaptadores, 416 tensores); modelo base: no disponible con precision |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en la configuracion de referencia (`-c 131072`); el adaptador no altera el contexto del base |
| Tipos de cuantizacion | Adaptador en GGUF con tensores A y B en fp32; base de referencia en Q4_K_M; otras cuantizaciones del mismo base no probadas |
| Idiomas soportados | en, ja (segun la model card); el contenido especializado es codigo Pascal |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | GGUF (`qwen-pascal-2396.lora.gguf`, 158.363.872 bytes) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base con arquitectura hibrida: bloques de atencion lineal (con proyecciones `attn_qkv`, `attn_gate` y `ssm_out`) y bloques de atencion completa (`attn_q`, `attn_k`, `attn_v`, `attn_output`). El LoRA cubre exactamente esas proyecciones y deja sin adaptar la cabeza de borrador MTP (`blk.64`), lo que explica la caida de velocidad descrita mas abajo. El rango es 16, alpha 32 (escala 2), con matrices A y B en fp32, exportadas con la herramienta `qlora_export` del entrenador `tch-fpc` (muestra `samples/qwen-lora`), un entrenador QLoRA escrito en Free Pascal sobre libtorch.

El entrenamiento se hizo en QLoRA sobre el GGUF Q4_K_M del base, con computo en bf16, en dos tarjetas AMD Radeon de 16 GB con ROCm, learning rate 1e-4, warm-up de 50 pasos, batch efectivo 2 y hasta 2.048 tokens por muestra. El conjunto de datos, `Tankoha/pascal-dialects-sft-v1`, contiene 5.147 muestras de entrenamiento y 272 de validacion; cada muestra se compilo y ejecuto con el compilador de su dialecto y su salida coincidio con la esperada. La perdida de validacion bajo de 0,2501 en el base a 0,1156 con el adaptador. El checkpoint publicado corresponde a la actualizacion 2.396 del entrenamiento. La fidelidad del fichero GGUF en `llama-server` frente al forward del entrenador muestra una diferencia media de |Δ log-prob| de 0,081 sobre el top 10, practicamente igual a la diferencia entre ambos frameworks sin adaptador (0,075).

## Capacidades

- Generacion de codigo Pascal en cinco dialectos: Free Pascal `objfpc`, Free Pascal en modo `delphi`, Unleashed Pascal (`{$mode unleashed}`), RemObjects Oxygene y Embarcadero Delphi aproximado con FPC.
- Razonamiento con modo thinking activable y desactivable; el adaptador mejora en ambos modos, con ventaja clara en thinking on.
- Soporte de tool calling mediante `--jinja` en `llama-server`; el chequeo de tool calls se mantiene en 20/20 con thinking on.
- Capacidad de vision opcional si se carga el proyector multimodal del base (`--mmproj`), aunque el adaptador no se ha entrenado para tareas visuales.
- Capacidades multilingues heredadas del base (en, ja declarados); no se han evaluado dialectos de Pascal fuera de los cinco entrenados.
- Decodificacion especulativa con la cabeza MTP del base (`--spec-type draft-mtp`), funcional aunque con menor tasa de aceptacion que sin adaptador.

## Casos de uso

- Migracion de codigo entre dialectos Pascal: dado un fragmento en Delphi, el adaptador puede reescribirlo en `objfpc` o en Oxygene, util en proyectos que pasan de Embarcadero a Free Pascal o viceversa. Es el caso mas directo porque los cinco dialectos estan en el entrenamiento.
- Generacion de unidades y programas Free Pascal en produccion: el modelo produce codigo que compila y ejecuta en la mayoria de los casos evaluados, lo que permite integrarlo en un pipeline que compile y ejecute como paso de validacion antes de aceptar la salida.
- Mantenimiento de bases de codigo legacy en Delphi: asistencia para completar procedimientos, adaptar APIs y generar stubs compatibles con el modo `delphi` de FPC, con contexto de 128k tokens para incluir varias unidades.
- Portabilidad a Oxygene para .NET: el salto en Oxygene (de 3 a 39 aciertos sobre 80 con thinking on) lo convierte en una herramienta realista para traducir codigo Pascal clasico a la sintaxis de RemObjects.
- Formacion y documentacion tecnica: generacion de ejemplos comentados en cada dialecto para manuales o cursos, ya que el modelo conoce las diferencias de directivas (`{$mode ...}`) y de biblioteca estandar entre variantes.
- Automatizacion de pruebas sobre codigo Pascal: el modelo puede proponer casos de prueba y pequenos programas de verificacion que se compilan y ejecutan en CI, aprovechando el soporte de tool calling para invocar el compilador.
- Asistente local en estaciones de trabajo con GPU de consumo: al caber en dos tarjetas de 16 GB a contexto completo, es viable como asistente de codigo Pascal sin depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluacion del autor sobre 320 prompts (80 por dialecto, separados del entrenamiento). "Passed" significa que la respuesta compilo, se ejecuto y su salida coincidio con la esperada.

| Dialecto | Thinking on, base | Thinking on, adaptador | Thinking off, base | Thinking off, adaptador |
|---|---|---|---|---|
| objfpc | 34 | 38 | 24 | 29 |
| FPC `delphi` | 35 | 37 | 20 | 34 |
| Unleashed | 22 | 46 | 16 | 41 |
| Oxygene | 3 | 39 | 0 | 39 |
| Total / 320 | 94 (29 %) | 160 (50 %) | 60 (19 %) | 143 (45 %) |
| Delphi (aproximacion, / 80) | 27 | 42 | 23 | 41 |
| Tool-call check / 20 | 20 | 20 | 20 | 19 |

- Con thinking on, 93 prompts pasaron de fallar a pasar y 27 al contrario (test de signos, p < 0,0001).
- Regresion en Python (HumanEval, 164 tareas × 2 semillas, thinking on): 326/328 → 322/328 (0 mejoras, 4 empeoramientos, p = 0,125, no significativo).
- Velocidad: 0,875 respecto al base; la aceptacion del borrador MTP cae de 0,795 a 0,689 porque la cabeza de borrador no se adapto.

## Requisitos de hardware

- VRAM estimada: el base en Q4_K_M ocupa unos 16,8 GB en disco; con el adaptador cabe en dos GPU de 16 GB a contexto de 128k con las 66 capas en GPU, segun el autor.
- GPU recomendadas: dos AMD Radeon de 16 GB (configuracion usada en entrenamiento e inferencia); en el ecosistema NVIDIA, dos GPU de 16 GB o una de 24 GB o superior para margen. No hay datos publicados para A100/H100.
- Cabe en GPU de consumo: si, en el escenario de dos tarjetas de 16 GB descrito; en una sola tarjeta de 16 GB no hay confirmacion en la informacion disponible.
- Despliegue: `llama-server` (llama.cpp) con `--lora`, `--mmproj` opcional, `-ngl 99`, `-c 131072`, `--jinja` y `--spec-type draft-mtp --spec-draft-n-max 4`. Ollama 0.40.13 ya no permite crear modelos con adaptadores LoRA, por lo que hay que usar llama.cpp directamente u otro frontend compatible.
- Latencia y throughput: no disponible en valores absolutos; el autor solo publica el ratio de velocidad frente al base (0,875).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-pascal-lora (este) | Adaptador de 39,6 M sobre base 27B | 128k | Pascal en 5 dialectos | Apache-2.0 | Hugging Face, requiere el base de Ollama |
| Qwen3.8-27B base | 27B (nominal) | 128k | Proposito general y codigo | Apache-2.0 | Ollama, Hugging Face |
| Adaptadores LoRA de codigo genericos para llama.cpp | Variable | Segun base | Codigo general, no Pascal | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de Pascal en la informacion proporcionada; la comparacion con el base si esta cuantificada en la tabla de benchmarks.

## Limitaciones y advertencias

- El adaptador esta especializado solo en Pascal; la capacidad general se comprobo unicamente con HumanEval y una prueba de tool calls.
- El dialecto Delphi se valido con el modo Delphi de FPC, no con el compilador de Embarcadero, por lo que puede haber diferencias de sintaxis o de biblioteca no detectadas.
- Los datos de entrenamiento fueron generados por modelos de lenguaje y filtrados por compilacion y ejecucion, no revisados manualmente; pueden contener patrones idiomaticos incorrectos que aun asi compilen.
- La cabeza MTP no se adapto, lo que reduce la velocidad al 0,875 del base y baja la aceptacion del borrador especulativo de 0,795 a 0,689.
- Dependencia estricta del base: se entreno sobre el Q4_K_M de Ollama `qwen3.8:27b`; otras cuantizaciones pueden funcionar pero no se probaron.
- Ollama 0.40.13 ya no permite crear modelos con LoRA, lo que obliga a usar `llama-server` u otro frontend de llama.cpp.
- Riesgo de alucinacion en APIs y bibliotecas poco comunes de cada dialecto; conviene compilar y ejecutar siempre la salida antes de usarla.
- Sesgos: no se han publicado analisis de sesgo en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tankoha/qwen3.8-27b-pascal-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Tankoha/pascal-dialects-sft-v1
- Entrenador tch-fpc: https://github.com/tankoha/tch-fpc
- Modelo base en Ollama: `qwen3.8:27b` (https://ollama.com)

# SolanaOS/Crust-Qwen-1.5B-Q8_0.gguf

## Resumen

Crust-Qwen 1.5B es un modelo de investigacion desarrollado por SolanaOS (bajo el paraguas CLAWD) orientado a la redaccion de borradores de demostraciones en Lean 4, con enfasis en ejemplos relacionados con Crust, Solana y contabilidad de blockchain. Se construye a partir de Qwen/Qwen2.5-Coder-1.5B-Instruct, sobre el que se ha fusionado (merge) un adaptador LoRA denominado Crust Prover directamente en los pesos, de modo que cada archivo GGUF publicado es un modelo autonomo que no requiere descargar el modelo base ni un adaptador separado.

El modelo tiene 1.543.714.304 parametros (aproximadamente 1,5B) y se distribuye en dos cuantizaciones GGUF: Q4_K_M (unos 940 MiB) y Q8_0 (unos 1,53 GiB). La ficha que nos ocupa corresponde a la variante Q8_0. Su relevancia actual es acotada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, y el propio autor advierte de que no se han publicado resultados de benchmarks de precision para los GGUF.

La propuesta de valor es concreta pero limitada: el modelo redacta el cuerpo de tacticas Lean 4 tras `:= by`, y el usuario debe validar la salida con el comprobador de Lean (`lean Example.lean`) e inspeccionar las axiomas con `#print axioms`. El modelo no verifica sus propias salidas ni audita contratos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct; detalles finos no disponibles) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el ejemplo de ejecucion documentado (`-c 4096`); contexto nativo del modelo base no confirmado en la informacion disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 2,6 GB |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Relacion con el base | Finetune (LoRA fusionado en los pesos) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-21 |
| Fecha de actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de aproximadamente 1,5B de parametros. Sobre ese checkpoint se ha aplicado un adaptador LoRA (Crust Prover) que posteriormente se ha fusionado en los pesos, produciendo un modelo unico. El autor documenta que el merge local verifico 56 tensores del adaptador y midio una diferencia maxima de logits de 4,53e-05 antes y despues de la fusion; se trata de una comprobacion numerica del merge, no de una comparativa entre las dos cuantizaciones GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El autor indica explicitamente que no se incluye ningun fine-tune externo de trazas matematicas en estas builds. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El unico resultado de evaluacion mencionado es que el adaptador fuente de 1.5B acepto el formato de salida esperado en una evaluacion de ocho tareas de demostracion, pero obtuvo 0/8 en aceptacion por parte de Lean; ese dato corresponde al adaptador, no a los GGUF publicados.

## Capacidades

- Generacion de texto y codigo en ingles, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Redaccion de cuerpos de tacticas Lean 4 tras `:= by`, con instrucciones para devolver unicamente la tactica sin Markdown ni prosa.
- Enfoque especifico en ejemplos de demostracion relacionados con Crust, Solana y contabilidad de blockchain.
- Formato conversacional (`conversational` en los tags del Hub), compatible con el modo `-cnv` de llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de razonamiento explicito (etiquetas think), vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Borrador de tacticas Lean 4 para teoremas sencillos: el modelo recibe el enunciado del teorema y devuelve el cuerpo de tactica tras `:= by`; el desarrollador lo inserta en un archivo `.lean` y lo valida con `lean Example.lean`. Es adecuado porque el autor ha disenado el prompt y el formato de salida especificamente para esta tarea.
- Asistencia en formalizacion de propiedades contables de blockchain: el fine-tune se ha orientado a ejemplos de Crust, Solana y contabilidad, por lo que puede proponer esqueletos de demostracion para invariantes de saldos o transferencias antes de que un humano los revise.
- Generacion de codigo auxiliar en pipelines de desarrollo: al estar basado en Qwen2.5-Coder, puede redactar fragmentos de codigo en ingles que el equipo revise; util como primer borrador en un flujo de CI/CD con revision humana obligatoria.
- Prototipado rapido en local con recursos limitados: la variante Q4_K_M ocupa unos 940 MiB y la Q8_0 unos 1,53 GiB, lo que permite ejecutar el modelo en un portatil o en una maquina sin GPU dedicada mediante llama.cpp.
- Evaluacion de investigacion sobre verificacion formal: el checkpoint sirve como punto de partida para medir cuanto puede aportar un LoRA de dominio a un modelo de 1,5B en tareas de Lean 4, dado que el autor reporta 0/8 de aceptacion en el adaptador fuente.
- Integracion en herramientas de edicion de Lean: el modelo puede invocarse desde un plugin o script que pase el enunciado del teorema y muestre la tactica propuesta al usuario, que decide si la aplica y ejecuta el comprobador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reporta precision de los GGUF, ni benchmarks de generacion de codigo o de chat. El unico dato de evaluacion es que el adaptador fuente de 1.5B obtuvo 0/8 en aceptacion por Lean en una evaluacion de ocho tareas de demostracion, resultado que corresponde al adaptador y no a los archivos GGUF publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,53 GiB en pesos para Q8_0 y unos 940 MiB para Q4_K_M, mas la memoria de la KV cache y overhead del runtime; con contexto de 4.096 tokens el consumo total es del orden de 2-3 GB en Q8_0 y 1,5-2 GB en Q4_K_M (estimacion, no dato publicado).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: llama.cpp es la opcion documentada por el autor (`llama-cli -m ./Crust-Qwen-1.5B-Q8_0.gguf -cnv -c 4096 -n 128 --temp 0`). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face. Otras opciones como Ollama, vLLM o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crust-Qwen 1.5B (Q8_0) | 1,5B | 4.096 en ejemplo documentado | Lean 4 / Crust / Solana | Apache 2.0 | GGUF en Hugging Face (0 descargas) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible en la informacion proporcionada | Codigo general | Apache 2.0 | Hugging Face |
| Modelos de demostracion formal de 1-2B | No disponible | No disponible | Lean 4 | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos de la misma categoria especializados en Lean 4 en la informacion proporcionada. Frente al base, Crust-Qwen anade el LoRA fusionado de Crust Prover y el enfoque en ejemplos de Crust y Solana, pero el autor no reporta mejoras cuantitativas de precision en los GGUF.

## Limitaciones y advertencias

- El autor advierte de que el modelo no verifica sus propias salidas, no audita contratos y no establece que los programas desplegados sean correctos; toda salida debe revisarse y comprobarse con Lean.
- El unico resultado de evaluacion disponible es 0/8 de aceptacion por Lean en el adaptador fuente, lo que sugiere una fiabilidad muy baja en la generacion de demostraciones validas.
- Mayor precision de cuantizacion (Q8_0 frente a Q4_K_M) no garantiza mejor precision en las demostraciones, segun el propio autor.
- Riesgo de alucinacion alto en un modelo de 1,5B especializado en un dominio tecnico estrecho; puede producir tacticas sintacticamente plausibles pero invalidas.
- Idioma limitado al ingles; no se documenta soporte de castellano ni de otros idiomas.
- Ventana de contexto de 4.096 tokens en el ejemplo documentado, insuficiente para archivos Lean extensos o contextos de proyecto grandes.
- Licencia Apache 2.0: permite uso comercial, pero el autor indica que la licencia cubre los archivos del modelo, no el compilador Crust ni ningun dataset de entrenamiento.
- Checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- No se dispone de informacion sobre sesgos conocidos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SolanaOS/Crust-Qwen-1.5B-Q8_0.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Compilador Crust: https://github.com/Solizardking/Crust

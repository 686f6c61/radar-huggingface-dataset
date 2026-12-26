# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4 es una version cuantizada de microsoft/Phi-4-reasoning, preparada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix (Wormhole y Blackhole). El repositorio empaqueta los pesos en tiles Tensix con cuantizacion de punto flotante en bloque (BFP): el MLP usa bfloat4_b, la atencion usa bfloat8_b y el resto de capas permanece en bf16.

El modelo resuelve el problema de desplegar un modelo de razonamiento del orden de decenas de miles de millones de parametros sobre aceleradores Tenstorrent con memoria y ancho de banda limitados, reduciendo el peso empaquetado a 11,042 GB con una divergencia media de KL de 0,01581 frente a BF16 medida sobre 14.528 posiciones de texto en ingles y coreano.

Es relevante ahora porque el ecosistema Tenstorrent (tt-metal, TT-NN, tt-forge) esta ganando atencion como alternativa a GPU para inferencia local y de borde, y este es uno de los pocos ports publicados de un modelo de razonamiento de Phi-4 con metricas de rendimiento y consumo energetico detalladas por numero de chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de microsoft/Phi-4-reasoning (detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 empaquetado: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; utilidades de unpack a BF16 |
| Idiomas soportados | Ingles (etiqueta del modelo); la evaluacion de KL incluye texto en coreano |
| Licencia | MIT (igual que el modelo base) |
| Formato de pesos | Pesos empaquetados en tiles Tensix dentro de `bfp4-packed/` (safetensors en el repositorio), con opcion de unpack a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint microsoft/Phi-4-reasoning, no un entrenamiento nuevo. La cuantizacion se realiza con la herramienta tensix-bfp-gptq de Xylolabs, que aplica formatos de bloque bfloat4_b y bfloat8_b y empaqueta los resultados en tiles Tensix para su ejecucion en tt-metal y TT-NN. El pipeline de referencia es GPTQ sobre pesos ya entrenados; no se dispone de informacion sobre los datos de entrenamiento originales de Phi-4-reasoning en la informacion proporcionada.

La innovacion tecnica destacable es el empaquetado especifico para Tensix, que permite ejecutar el modelo en Wormhole y Blackhole sin reordenar los pesos en tiempo de ejecucion. El autor reporta que la decodificacion greedy de 32 tokens coincide 32/32 con transformers y que la PCC por capa es >= 0,999992, lo que indica una fidelidad numerica alta frente al BF16 de referencia. La divergencia media de KL es de 0,01581 sobre 14.528 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento heredado de Phi-4-reasoning.
- Razonamiento multi-paso y cadenas de pensamiento largas (el modelo base esta entrenado para razonamiento; las etiquetas think no se mencionan en la model card de este port).
- Inferencia sobre NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Ejecucion en configuraciones de 1, 2 y 4 chips Blackhole con escalado medido.
- Desempaquetado a BF16 con tensix-bfp-gptq para inspeccion o reutilizacion de pesos.
- Integracion con flujos de agentes de codigo mediante instrucciones de quickstart en texto plano.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones Tenstorrent: desplegar un modelo de razonamiento en TT-QuietBox 2 con 1, 2 o 4 chips Blackhole, usando tensix-runner para obtener 38,85-78,86 tok/s de decodificacion segun el numero de chips.
- Razonamiento con restricciones energeticas: en un escenario de 91,2 W y 2,194 J/tok por chip, el modelo es adecuado para entornos donde el consumo por token importa mas que el pico de rendimiento, como laboratorios o despliegues de borde.
- Evaluacion comparativa de cuantizacion: servir de referencia BFP4 para medir la perdida de fidelidad (KL 0,01581) frente a BF16 en tareas de generacion en ingles, replicando la metodologia de 14.528 posiciones del autor.
- Investigacion en aceleradores Tensix: usar los kernels de tensix-kernels para validar nuevas implementaciones de atencion y MLP en BF16/BFP4 con un caso de prueba real de Phi-4-reasoning.
- Prototipado academico de razonamiento en hardware no-GPU: poner a disposicion de un grupo de investigacion un checkpoint de razonamiento en un acelerador abierto sin depender de CUDA.
- Reempaquetado y verificacion de portabilidad: descomprimir `bfp4-packed/` a BF16 y reejecutar en transformers para comparar salidas (greedy 32/32) antes de un despliegue productivo.
- Integracion en pipelines de agentes internos: el prompt de quickstart permite que un agente de codigo lance automáticamente el modelo en tensix-runner, util para entornos de pruebas automatizadas en CI.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (p300c, limite de placa 180 W, batch 1, decode trazado simple, MTP desactivado):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Fidelidad de cuantizacion:

| Variante | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
| --- | --- | ---: | ---: |
| Xylolabs BFP4 (`bfp4-packed/`) | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 11,042 | 0,01581 |

Nota: el KL se calcula sobre 14.528 posiciones de WikiText-2 (ingles) y Wikipedia en coreano. No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) para este checkpoint. La decodificacion greedy de 32 tokens coincide 32/32 con transformers y la PCC por capa es >= 0,999992, medido con tensix-runner del 2026-12-15 (1 chip) y 2026-12-16 (2 y 4 chips), tensix-kernels del 2026-12-14 y TT-NN 0.83.0.

## Requisitos de hardware

- Aceleradores soportados: NPUs Tenstorrent Wormhole y Blackhole, con paquetes empaquetados como tiles Tensix.
- Memoria: el repositorio ocupa 11,0 GB con los pesos BFP4 empaquetados; se desaconseja inferir VRAM exacta porque el recuento de parametros del repositorio no esta verificado y no se documenta el espacio de activaciones.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (TT-QuietBox 2), con potencias de 91,2 W, 165,2 W y 248,9 W respectivamente.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, A100, H100); el artefacto esta disenado para Tensix y no para CUDA.
- Despliegue: tensix-runner (ejecucion) mas tensix-kernels; TT-NN 0.83.0 como dependencia en la medicion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 1.587,08 a 4.198,00 tok/s y decode tg128 de 38,85 a 78,86 tok/s segun el numero de chips, segun la tabla anterior.
- Eficiencia energetica: 2,194 J/tok con 1 chip, 2,351 J/tok con 2 chips y 3,285 J/tok con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Phi-4-reasoning-Tenstorrent-Tensix-BFP4 (este) | No disponible | No disponible | 38,85-78,86 tok/s decode en Blackhole (1-4 chips); KL 0,01581 frente a BF16 | MIT | Hugging Face (29 descargas) y tensix-runner |
| microsoft/Phi-4-reasoning (base) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Referencia de fidelidad (BF16); 32/32 coincidencia greedy con el port | MIT, segun la model card de este repositorio | Hugging Face |
| Otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ para GPU) | No disponible | No disponible | No disponible | Varía | No disponible en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos sobre otras cuantizaciones de Phi-4-reasoning ni del resto de rivales que el autor menciona como disponibles en BENCHMARKS.md.

## Limitaciones y advertencias

- La model card solo declara ingles como idioma soportado, aunque la evaluacion de KL incluya coreano; el comportamiento en castellano u otros idiomas no esta verificado.
- La cuantizacion a bfloat4_b en MLP introduce una divergencia media de KL de 0,01581, que puede degradar tareas de razonamiento sensibles a errores numericos; se recomienda validar por tarea antes de produccion.
- No se han publicado resultados en benchmarks de tarea (MMLU, HumanEval, GSM8K), por lo que no se puede afirmar el rendimiento de razonamiento tras la cuantizacion.
- El modelo base tiende a la alucinacion en preguntas factuales; su modo de razonamiento agrava la exposicion de cadenas de pensamiento largas en entornos sin filtros.
- El artefacto esta ligado a la pila Tenstorrent (tiles Tensix, tt-metal, TT-NN, tensix-runner); no es un checkpoint portable directo en frameworks estandar sin desempacar a BF16.
- Las mediciones de rendimiento se hicieron con versiones concretas de software (TT-NN 0.83.0, tensix-runner del 2026-12-15/16, tensix-kernels del 2026-12-14); los numeros pueden variar con otras versiones.
- Proyecto comunitario independiente: la propia model card indica que no esta afiliado ni respaldado por Tenstorrent Inc., cuyas marcas se mencionan de forma nominativa.
- La licencia MIT hereda las condiciones del modelo base; se debe citar microsoft/Phi-4-reasoning y revisar NOTICE por modificaciones.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar memoria ni dimensionar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels

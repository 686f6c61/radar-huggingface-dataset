# PsychoLogic/bison-1-IQ3_M-GGUF

## Resumen

bison-1-IQ3_M-GGUF es una cuantización en formato GGUF del modelo baselabs/bison-1, un ajuste fino de decisión (decision model) construido sobre google/gemma-4-31B-it. Lo publica el usuario PsychoLogic en Hugging Face y su propósito es hacer viable el despliegue del modelo original en tarjetas gráficas de 16 GB de VRAM, manteniendo la semántica de los pesos originales. El archivo cuantizado ocupa 15,0 GB, lo que permite tener el modelo residente en memoria junto con una caché KV en q8_0 y una ventana de contexto de 4096 tokens.

El modelo base es un transformer denso de unos 32.100 millones de parámetros (32,1 B), derivado de la familia Gemma 4 de Google. La modificación de Baseten (responsable de bison-1) consiste en un ajuste fino orientado a la emisión de veredictos estructurados mediante el mecanismo denominado OpenJev, con una ranura de lectura basada en slot_lm (readout.json). No se trata, por tanto, de un modelo conversacional generalista, sino de un componente especializado en tomar decisiones discretas (SHORT, LONG, PASS, VETO) sobre indicaciones de entrada.

Su relevancia actual radica en que demuestra un flujo de cuantización y servicio reproducible sobre llama.cpp para modelos con soporte de decision-model, incluyendo un script puente (onejev_gemma4_bridge.py) que adapta la implementación upstream de OpenJev —pensada originalmente para el backbone Qwen3.5— al backbone Gemma 4. La licencia es mixta: modificaciones MIT sobre una base Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con cabeza de decisión OpenJev (slot_lm) |
| Parametros totales | 32.106.631.740 (32,1 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuración de servicio medida |
| Tipos de cuantizacion | IQ3_M (fichero de 15,0 GB); cuantizado desde F16 |
| Idiomas soportados | no disponible |
| Licencia | mit-mods-plus-apache-base (modificaciones MIT, base Apache-2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4 (google/gemma-4-31B-it), con 32,1 B de parámetros. Sobre esa base, Baseten aplica un ajuste fino de decisión que introduce el mecanismo OpenJev: una plantilla systemone embebida y una cabeza de lectura slot_lm definida en readout.json. El GGUF conserva la marca gemma4.decision.type = openjev y la plantilla systemone incrustada, con temperaturas de 1.0/1.0/1.0 (el autor indica que Baseten no publica calibración ajustada y que se sigue la convención de mammoth-1).

La conversión se realizó con llama.cpp (convert_hf_to_gguf.py y llama-quantize, sobre el commit master 0a731cc más parches del conversor incluidos en patches/). Un detalle técnico relevante: la implementación upstream de OpenJevModel está indexada al backbone Qwen3.5, por lo que para servir este modelo es necesario ejecutar onejev_gemma4_bridge.py (Python puro, sin cambios en C++) contra un árbol de llama.cpp con soporte de decision-model; la detección se basa en readout.json con slot_lm y en config model_type = gemma4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste de decisión.

## Capacidades

- Emisión de veredictos de decisión discretos: SHORT, LONG, PASS y VETO, con una fuerte orientación direccional (perfil SHORT dominante).
- Lectura estructurada mediante ranura slot_lm (readout.json), propia del mecanismo OpenJev.
- Servicio con llama.cpp upstream master, con atención flash activada (-fa on) y caché KV en q8_0.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el repo).
- Uso conversacional limitado según la etiqueta del repo, aunque el propósito real es la toma de decisiones.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Señalización de decisión en sistemas de trading o simulación: el modelo emite veredictos SHORT/LONG/PASS/VETO sobre indicaciones de entrada, con una distribución medida de 6754 SHORT, 993 LONG, 91 PASS y 16 VETO sobre 7854 llamadas reales, lo que lo hace adecuado como asiento secundario o de contraste frente a un modelo primario de mayor tamaño.
- Validación cruzada de decisiones (seat secundario): con un 75,9 % de acuerdo con el asiento primario de 27 B en la ventana de 14 días medida, sirve para detectar divergencias y revisar el libro de operaciones ADD/DROP/FLIP por llamada.
- Despliegue en hardware de gama media: al caber en una tarjeta de 16 GB (RTX 5060 Ti, 15.846 MiB) con una instancia residente, permite montar un servicio de decisión de bajo coste sin GPU de datacenter.
- Filtrado y triaje previo en pipelines: dado que casi nunca se abstiene (PASS 1 %, VETO 0,2 %), puede emplearse como primera etapa que descarta o marca entradas antes de un modelo más caro.
- Investigación sobre modelos de decisión: el repositorio incluye el puente onejev_gemma4_bridge.py y los parches del conversor, lo que facilita reproducir y auditar el flujo de cuantización y servicio para la familia Gemma 4.
- Pruebas de robustez y estabilidad en producción: el autor reporta 0 errores en 7854 llamadas durante 14 días con una instancia residente, un dato útil para evaluar la fiabilidad del stack llama.cpp con modelos de decisión.
- Evaluación de calibración y sesgo direccional: la marcada asimetría SHORT/LONG permite estudiar el comportamiento del modelo ante distintos umbrales y temperaturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de servicio y acuerdo:

| Metrica | Valor |
|---|---|
| Llamadas de decisión reales | 7.854 |
| Ventana de medición | 14 días en vivo |
| Errores | 0 |
| Acuerdo de veredicto con asiento primario de 27 B | 75,9 % |
| Distribución SHORT | 6.754 |
| Distribución LONG | 993 |
| Distribución PASS | 91 |
| Distribución VETO | 16 |
| Abstención (PASS) | 1 % |
| Veto | 0,2 % |
| SHORT | 86 % |

## Requisitos de hardware

- VRAM estimada: 15,0 GB para el fichero IQ3_M, más la caché KV en q8_0; el autor lo sirve residente en una RTX 5060 Ti de 15.846 MiB con -c 4096.
- GPU recomendadas: RTX 5060 Ti (verificada por el autor); cualquier GPU con 16 GB o más de VRAM debería ser suficiente para la configuración medida.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB; no se indica comportamiento en GPUs de 12 GB o menos.
- Opciones de despliegue: llama.cpp upstream master con soporte de decision-model (verificado en una compilación limpia de noviembre de 2026), con los parámetros -c 4096 -b 2048 -ub 2048 -fa on -ngl auto y caché KV q8_0. Requiere ejecutar onejev_gemma4_bridge.py contra el árbol de llama.cpp. No se indica soporte para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| bison-1-IQ3_M (este) | 32,1 B | 4096 (config. medida) | GGUF | MIT + Apache-2.0 | Cuantización IQ3_M, 15,0 GB, decision model OpenJev |
| baselabs/bison-1 | 32,1 B | no disponible | safetensors (presumible) | MIT + Apache-2.0 | Modelo base sin cuantizar; requiere más VRAM |
| google/gemma-4-31B-it | 31 B aprox. | no disponible | no disponible | Apache-2.0 | Base instructiva original, sin cabeza de decisión |
| karpo-31B | no disponible | no disponible | GGUF | no disponible | Referencia de huella de 15 GB citada por el autor |

## Limitaciones y advertencias

- Modelo especializado en decisión, no un asistente general: su uso conversacional o de generación libre no está respaldado por la información disponible.
- Fuerte sesgo direccional: SHORT 86 %, PASS 1 %, VETO 0,2 %; el acuerdo bruto con un asiento de referencia es una señal débil de similitud, y la comparación accionable es el libro ADD/DROP/FLIP por llamada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de veredictos, el riesgo se traslada a decisiones erróneas más que a texto inventado.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Limitación de contexto: la configuración medida es de 4096 tokens; no se documenta soporte de ventanas mayores en esta cuantización.
- Restricciones de licencia: licencia mixta MIT (modificaciones de Baseten) sobre base Apache-2.0 (Gemma 4); es necesario revisar LICENSE, NOTICE y LICENSE-APACHE-2.0.txt antes de uso comercial, y respetar la atribución al modelo base.
- Dependencia de un stack concreto: requiere llama.cpp con soporte de decision-model y la ejecución del puente onejev_gemma4_bridge.py; no funciona con un llama.cpp estándar sin ese soporte.
- Sin calibración ajustada: temperaturas fijadas a 1.0/1.0/1.0 por convención (mammoth-1), no por calibración publicada por Baseten.
- Fecha de creación del repo (2026-11-27) y verificación sobre una compilación master de noviembre de 2026: la reproducibilidad futura depende de ese estado del código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PsychoLogic/bison-1-IQ3_M-GGUF
- Modelo base: https://huggingface.co/baselabs/bison-1
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- llama.cpp (conversor y cuantizador): https://github.com/ggerganov/llama.cpp
- Script puente incluido en el repo: onejev_gemma4_bridge.py (referenciado en la model card)
- Parches del conversor: patches/ (incluidos en el repo)
- Sumas de verificación: SHA256SUMS (incluido en el repo)
- Licencias: LICENSE, NOTICE, LICENSE-APACHE-2.0.txt (incluidas en el repo)

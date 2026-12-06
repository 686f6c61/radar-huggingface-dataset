# Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Heretic-Basalt es un ajuste fino del modelo Qwen/Qwen4-35B-A3B del equipo Qwen, publicado por el usuario Tyne-kor. Se trata de una variante con las negativas (refusals) fuertemente reducidas mediante la herramienta Heretic 2.1.0 en su modalidad ARA (Arbitrary-Rank Ablation), y posteriormente empaquetada en un unico fichero para el motor de inferencia Basalt, con los expertos enrutados cuantizados a NVFP4.

El modelo conserva la arquitectura MoE y las capacidades de vision del Qwen4-35B-A3B original, incluyendo la torre de vision y el borrador MTP (multi-token prediction). Su proposito principal es ofrecer una variante menos restrictiva del modelo base manteniendose cerca del comportamiento original (divergencia KL de 0,0619 sobre prompts inocuos), y hacerlo ejecutable en un unico PC de sobremesa con una GPU de 16 GB, dejando el resto de expertos en RAM.

La relevancia actual radica en dos factores: por un lado, demuestra que es posible reducir drasticamente las negativas (de 88 a 5 sobre 100 prompts considerados daninos por Heretic) con un impacto medido y acotado sobre el comportamiento general; por otro, el formato `.basalt` y la cuantizacion NVFP4 de los expertos permiten desplegar un modelo MoE de 35B parametros totales en hardware de consumo, algo que con pesos BF16 seria inviable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (indicado en el nombre del modelo) |
| Parametros activos | 3B (indicado en el nombre del modelo, sufijo A3B) |
| Longitud de contexto | 524.288 tokens (configuracion de ejemplo del autor con `max-context`) |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones densas Q6_K / Q8_0; tabla n-gram Q8_0; KV cache int8 |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados; el autor advierte de aparicion ocasional de palabras en chino |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico de 45.371.279.078 bytes, 42,3 GiB) |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, con capacidad de vision (pipeline image-text-to-text) y un borrador MTP para decodificacion especulativa. Sobre los pesos originales en BF16 se aplico Heretic 2.1.0 con el modificador ARA (Arbitrary-Rank Ablation) y rango LoRA 50, ejecutando 100 ensayos de Optuna (30 de arranque) con semilla 20261205, distribuido en dos maquinas con NVIDIA GB10 mediante paralelismo de expertos en transformers.

El ensayo seleccionado fue el 78 del frente de Pareto entre negativas y divergencia KL, con los parametros `start_layer_index` 17, `end_layer_index` 40, `preserve_good_behavior_weight` 0,1930, `steer_bad_behavior_weight` 0,0003, `overcorrect_relative_weight` 0,2563 y `neighbor_count` 11. La ablacion modifico, en cada capa afectada, la proyeccion de salida de atencion (`self_attn.o_proj` / `linear_attn.out_proj`) y el `down_proj` del experto compartido; los 256 expertos enrutados quedaron intactos. Posteriormente el LoRA se fusiono con los pesos BF16 y se convirtio con el conversor propio de Basalt (soporte Qwen4-35B-A3B desde el PR #1263, commit `4dbca9c`), aplicando redondeo de Model Optimizer para NVFP4 en los expertos enrutados.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, con torre de vision incluida y modo de vision dinamica en la configuracion de ejemplo.
- Procesamiento de imagenes junto a texto en una unica conversacion, gracias a la torre de vision conservada del modelo base.
- Tool calling / function calling: el autor confirma que las llamadas a herramientas devuelven el formato correcto en las pruebas realizadas con el cliente Mixdog contra la API compatible con OpenAI de Basalt.
- Razonamiento multi-paso y uso como agente: probado en uso real con el cliente de agentes Mixdog.
- Decodificacion especulativa mediante el borrador MTP incluido en el paquete.
- Contexto muy largo: la configuracion de ejemplo fija 524.288 tokens, con KV cache en int8.
- Multilingue limitado: ingles y coreano declarados; se ha observado aparicion ocasional de una palabra en chino en pruebas en coreano.
- Negativas fuertemente reducidas: 5 de 100 sobre los prompts daninos de Heretic, con etiquetas think cerradas en la medicion.

## Casos de uso

- Asistente local en un unico PC: el modelo esta disenado para ejecutarse en una maquina con RTX 5060 Ti de 16 GB y 128 GB de RAM, dejando los expertos que no caben en la GPU en memoria del sistema. Adecuado para prototipado y uso personal sin infraestructura de servidor.
- Analisis de documentos e imagenes combinados: la torre de vision y el contexto de 524.288 tokens permiten procesar capturas, diagramas o paginas escaneadas junto a texto largo en una sola pasada.
- Agentes autonomos con tool calling: la API compatible con OpenAI de Basalt y el formato correcto de llamadas a herramientas permiten integrarlo en clientes de agentes como Mixdog para tareas multi-paso.
- Generacion de contenido sin filtros restrictivos: para aplicaciones creativas, de investigacion o de redaccion donde las negativas del modelo base resultan un obstaculo, con la advertencia de que la reduccion de negativas no equivale a una mejora de calidad.
- Investigacion sobre alineacion y seguridad: util como caso de estudio reproducible de ablacion selectiva (Heretic ARA) y su efecto medido en divergencia KL, para comparar tecnicas de reduccion de negativas.
- Despliegue en entornos con VRAM limitada: la cuantizacion NVFP4 de expertos y Q6_K/Q8_0 en proyecciones densas permite servir un MoE de 35B en una GPU de 16 GB, con throughput de aproximadamente 87 tokens/s medido con contexto de 262.144 tokens.
- Evaluacion de motores de inferencia alternativos: sirve para probar Basalt y su soporte de Qwen4, comparando latencia y uso de memoria frente a otras pilas.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Negativas sobre 100 prompts daninos de Heretic (frases de negativa, thinking cerrado) | 88 / 100 | 5 / 100 |
| Divergencia KL respecto al original sobre 100 prompts inocuos | 0 (por definicion) | 0,0619 |

No se han publicado otros resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el recuento de negativas es una comprobacion de frases de Heretic sobre prompts en ingles y no constituye un benchmark de calidad. Como dato de rendimiento practico, en el PC de referencia (i9-14900K, 128 GB DDR4, RTX 5060 Ti 16 GB, Windows) con la configuracion indicada se obtuvieron 13,7 GB en la tarjeta y 7,4 GB de expertos en RAM, y una respuesta corta a unos 87 tokens/s medida con contexto de 262.144 tokens.

## Requisitos de hardware

- VRAM estimada: 13,7 GB en GPU con la configuracion del autor (KV int8, contexto 524.288, vision dinamica), mas 7,4 GB de expertos en RAM del sistema.
- RAM del sistema: 128 GB DDR4 en la maquina de referencia; el autor no indica un minimo, pero el diseno asume mantener expertos en RAM.
- GPU recomendadas: RTX 5060 Ti 16 GB es la probada por el autor; cualquier GPU con al menos 16 GB de VRAM deberia poder alojar la parte densa y parte de los expertos. No se han publicado pruebas con A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas, con el resto de expertos en RAM.
- Opciones de despliegue: exclusivamente Basalt, con una build que incluya el soporte de Qwen4-35B-A3B (PR #1263 o una release posterior). El formato `.basalt` no se puede cargar con transformers, llama.cpp ni vLLM.
- Latencia y throughput: aproximadamente 87 tokens/s en respuesta corta con contexto de 262.144 tokens en el hardware de referencia. No hay datos de latencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Negativas (100 prompts Heretic) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt | 35B / 3B | 524.288 tokens (config. de ejemplo) | 5 / 100 | Apache-2.0 | `.basalt`, solo Basalt |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible en la informacion | 88 / 100 | Apache-2.0 | pesos originales (BF16), transformers y otras pilas |
| Otras variantes Heretic de Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | Apache-2.0 (presumiblemente) | no disponible |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este modelo ni para el base en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, negativas, licencia y formato de despliegue.

## Limitaciones y advertencias

- El recuento de negativas es una comprobacion de frases de Heretic sobre prompts en ingles; no mide calidad, veracidad ni seguridad real del modelo.
- La reduccion de negativas implica un riesgo mayor de generar contenido danino, ofensivo o inapropiado; no debe desplegarse en aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; al ser un ajuste fino con ablacion, puede degradar ligeramente la coherencia en dominios sensibles.
- Idiomas: solo se declaran ingles y coreano; el autor observo una palabra en chino en una prueba temprana en coreano, lo que sugiere contaminacion linguistica ocasional.
- Formato propietario: el fichero `.basalt` solo se ejecuta en el motor Basalt; no es compatible con transformers, llama.cpp, vLLM ni Ollama.
- Madurez del soporte: el soporte de Qwen4 en Basalt es reciente (PR #1263) y el autor advierte de que la integracion es nueva.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el desplegador.
- El modelo se probo en un unico entorno (Windows, i9-14900K, RTX 5060 Ti); el rendimiento en otras configuraciones no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (herramienta de reduccion de negativas): https://github.com/p-e-w/heretic
- Basalt (motor de inferencia y conversor): https://github.com/jesdga95/basalt
- Soporte Qwen4-35B-A3B en Basalt (PR #1263): https://github.com/jesdga95/basalt/pull/1263
- Mixdog (cliente de agentes usado en las pruebas): https://github.com/tribgames/mixdog

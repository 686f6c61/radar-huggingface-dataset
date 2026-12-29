# quant-mind/Hy4.1-flash-GSQ-RCO-IQ2_XXS-granite

## Resumen

Hy4.1-flash-GSQ-RCO-IQ2_XXS-granite es una cuantizacion extrema a 2 bits por peso del modelo multimodal tencent/Hy4.1-flash, publicada por quant-mind en un formato propietario denominado `.granite`. No es un GGUF ni un checkpoint de safetensors: solo puede leerse con el motor de inferencia Granite, que segun la model card ejecuta sobre dos RTX 3090 en tensor parallel y soporta entrada de texto e imagen.

El paquete redistribuye todos los tensores del modelo original (procedentes de ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF en cuantizacion IQ2_XXS), junto con un borrador de decodificacion especulativa DFly 2.1 parcialmente redondeado a Q8_0, el codificador de imagen BF16 y la configuracion y tokenizer de tencent/Hy4.1-flash. Es relevante porque permite ejecutar un modelo multimodal en hardware consumer de 24 GB por GPU, a costa de una degradacion notable de la calidad en texto plano.

El repositorio ocupa 46,3 GB, aunque requiere ademas una tabla de n-gramas externa (`Hy4.1-flash-Engram-BF16.gguf`, 118 GiB) alojada en disco NVMe rapido para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base tencent/Hy4.1-flash; inferencia con borrador DFly 2.1 y tabla Engram) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens segun el ejemplo de lanzamiento (`--max-context 65536`) |
| Tipos de cuantizacion | IQ2_XXS (aprox. 2 bits por peso) en pesos principales; borrador parcialmente Q8_0 desde BF16; codificador de imagen BF16; tabla Engram BF16 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (licencia "other" del base model) |
| Formato de pesos | `.granite` (propietario del motor Granite; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base, ya que la cuantizacion no modifica la estructura del original: "every tensor of the model, bit for bit, only the blocks' order changes". Si se conoce la composicion del paquete: pesos IQ2_XXS de `ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF` (commit `d889a8ef`), un drafter DFly 2.1 tomado de `dfly-Hy4.1-flash-BF16.gguf` y redondeado parcialmente de BF16 a Q8_0, un codificador de imagen `mmproj-Hy4.1-flash-BF16.gguf` sin modificar, y configuracion, tokenizer y plantilla de chat de `tencent/Hy4.1-flash` (commit `e0835510`).

La innovacion tecnica del despliegue es la decodificacion especulativa con el drafter DFly 2.1 (`--spec 8`, ocho tokens propuestos) y una tabla de n-gramas leida en ejecucion desde disco (Engram), una ruta alejada del peso en memoria a cambio de una penalizacion de almacenamiento de 118 GiB. Se requiere Granite `5740f387` o superior, y `45aca5a0` para el soporte de imagenes. No consta informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: pipeline `image-text-to-text`, capacidad de recibir imagenes junto con texto.
- Inferencia acelerada mediante decodificacion especulativa con drafter DFly 2.1 y hasta 8 tokens propuestos.
- Ventana de contexto larga (65.536 tokens) configurable al arrancar.
- Lectura de tabla de n-gramas en tiempo de ejecucion (Engram) para modelado de secuencia recurrente.
- No hay datos disponibles sobre tool calling, function calling, agentes, capacidad multilingue, razonamiento matemetico o modo thinking.

## Casos de uso

- Inferencia multimodal en laboratorio con dos RTX 3090: el paquete encaja en 48 GB totales de VRAM repartidos en tensor parallel y permite ejecutar un modelo de imagen-texto sin servidor en la nube.
- Prototipado academico de cuantizacion a 2 bits: el repositorio permite reproducir mediciones de divergencia KL, perplejidad y coincidencia de token principal frente a BF16 sobre WikiText-2.
- Experimentos de decodificacion especulativa: el drafter DFly 2.1 incluido permite medir tasas de aceptacion y aceleracion con configuraciones `--spec` variables.
- Evaluacion del compromiso calidad-memoria: util para comparar IQ2_XXS frente a otras cuantizaciones del mismo modelo base antes de decidir un despliegue real.
- Investigacion sobre compresion agresiva en modelos multimodales: el codificador de imagen se mantiene en BF16 mientras los pesos del modelo bajan a 2 bits, lo que aísla el impacto de la cuantizacion en la parte textual.
- Escenarios de demo offline con contexto de 65.536 tokens: por ejemplo, analisis de documentos escaneados o planos junto con un texto extenso, sin salir de la maquina local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad frente a BF16:

| Metrica | Valor |
|---|---|
| Divergencia KL media (WikiText-2, 100 textos, 25.500 filas, sin plantilla de chat) | 0,844 ± 0,062 (mediana 0,176) |
| Coincidencia de token principal frente a BF16 | 72,04 % |
| Perplejidad IQ2_XXS | 39,44 |
| Perplejidad BF16 de referencia | 32,71 ± 0,92 |
| SHA-256 del paquete | `c870c188da442042724bceb8c3d18b42fbc2ab98d576849226846781729063cf` |

## Requisitos de hardware

- VRAM: el modelo esta pensado para dos GPUs en tensor parallel; la model card cita explicitamente dos RTX 3090 (24 GB cada una, 48 GB totales). No se detalla el reparto exacto ni el consumo pico.
- GPU recomendadas: RTX 3090 en pareja con tensor parallel; no hay datos para A100, H100, RTX 4090 ni otros modelos.
- Consumer GPU: si, en la configuracion de dos RTX 3090 indicada por el autor.
- Almacenamiento: imprescindible NVMe rapido por la tabla de n-gramas Engram BF16 de 118 GiB, adicional al repositorio de 46,3 GB.
- Despliegue: exclusivamente mediante el motor Granite (`granite serve model.granite --engram Hy4.1-flash-Engram-BF16.gguf --gpu 0,1 --max-context 65536 --spec 8 --vision dynamic`). No compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un formato propietario.
- Version de software: Granite `5740f387` o posterior; `45aca5a0` para vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quant-mind/Hy4.1-flash-GSQ-RCO-IQ2_XXS-granite | `.granite` (propietario) | IQ2_XXS (~2 bits) | 65.536 tokens (configuracion de ejemplo) | tencent-hy-license | Solo con motor Granite |
| ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF | GGUF | IQ2_XXS y otras; BF16 para drafter, mmproj y Engram | No disponible | No disponible en la informacion | Compatible con motores GGUF y con Granite |
| tencent/Hy4.1-flash | No disponible (presumiblemente safetensors) | BF16 | No disponible | tencent-hy-license | Modelo base original |

El valor diferencial de esta ficha es el reempaquetado a formato `.granite`, orientado a un solo motor y a dos RTX 3090; el GGUF de ISTA-DASLab conserva los mismos tensores de base y es la referencia para herramientas GGUF.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada sustancialmente el texto plano: la perplejidad sube de 32,71 (BF16) a 39,44 y solo el 72,04 % de los tokens principales coinciden con BF16.
- El formato `.granite` no es interoperable: no funciona con llama.cpp, vLLM, Ollama ni TGI, y solo Granite lo lee.
- Dependencia de una tabla de n-gramas de 118 GiB en disco rapido, que condiciona despliegues y aumenta el coste de almacenamiento frente al propio repositorio (46,3 GB).
- Requiere un commit concreto del motor (en adelante `5740f387`, y `45aca5a0` para vision), lo que limita la reproducibilidad si el proyecto cambia.
- Licencia tencent-hy-license con etiqueta "other": conviene revisar las condiciones para uso comercial antes de produccion.
- No consta soporte de idiomas, ni capacidades verificadas de tool calling, agentes o modo thinking; la evaluacion de calidad publicada es solo de modelado de lenguaje sobre WikiText-2, sin metricas de vision.
- Riesgo de alucinacion no evaluado en la informacion proporcionada, y probablemente amplificado por la cuantizacion agresiva.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Hy4.1-flash-GSQ-RCO-IQ2_XXS-granite
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- GGUF de referencia (tensores, drafter, mmproj): https://huggingface.co/ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF
- Motor Granite: https://github.com/quantforge-br/granite

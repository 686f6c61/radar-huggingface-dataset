# Xylolabs/Qwen3-VL-2B-Instruct-tt-model

## Resumen
`Xylolabs/Qwen3-VL-2B-Instruct-tt-model` es un paquete de despliegue listo para ejecutar el modelo `Qwen/Qwen3-VL-2B-Instruct` de Qwen en una unica chip Tenstorrent Blackhole. Lo publica Xylolabs, un proyecto comunitario independiente de Tenstorrent, y se presenta como un bundle para el gestor `tt-model-manager`, con los pesos en formato `bfp8` (block floating point de 8 bits) empaquetados especificamente para el acelerador Tensix. El checkpoint derivado corresponde a una exportacion `bfp8-packed/` del repositorio `Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix`, en el commit `0fde0af240a9`.

El modelo base es un Qwen3-VL de 2.000 millones de parametros en modo instruct, con arquitectura transformer, vision y contexto segun se indica en la ficha para tareas de generacion de texto; el pipeline declarado es `text-generation` y la model card indica que el endpoint acepta prompts de texto para este checkpoint. Su relevancia ahora reside en que permite servir inferencia de un modelo de 2B en hardware non-x86 con un consumo medido de 65 W de media durante una decodificacion de 512 tokens y un rendimiento de 163,2 tokens por segundo en decodificacion.

No es un modelo nuevo en cuanto a pesos: se trata de una receta de ejecucion optimizada (cuantizacion bfp8 y kernels Tensix) para una placa concreta, lo que lo hace util para desarrolladores que quieran desplegar inferencia local de bajo consumo sin GPU NVIDIA. La licencia es Apache-2.0 tanto para el codigo del bundle como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL, base `Qwen/Qwen3-VL-2B-Instruct`) |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la model card reporta una prueba de decodificacion tras 4.096 tokens |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | `bfp8-packed/` (exportacion no safetensors estandar, específica de Tenstorrent/Tensix) |

## Arquitectura y entrenamiento
El paquete hereda la arquitectura Qwen3-VL de 2B parametros en variante instruct: un transformer con atencion completa y, segun el modelo base, capacidades de vision; en este bundle el endpoint declarado sirve generacion de texto mediante chat template. No se dispone de datos concretos en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base; esos datos deben consultarse en la ficha de `Qwen/Qwen3-VL-2B-Instruct`.

La aportacion tecnica del bundle es la cuantizacion bfp8 empaquetada para la arquitectura Tensix de Tenstorrent y su ejecucion con `tensix-runner` y `tensix-kernels` (v0.4.0 en la medicion) sobre `ttnn 0.83.0`. El launcher instalado por `install.sh` fija las versiones de TT-NN (0.83.0) y SFPI (7.96.0) y los commits de los kernels, lo que garantiza reproducibilidad. La medicion reportada sobre una chip Blackhole p300c de un TT-QuietBox 2 con limite de 180 W y CPU boost desactivado indica 10.957 tok/s de prefill (prompt de 512 tokens) y 163,2 tok/s de decodificacion (128 tokens desde el inicio), bajando a 130,3 tok/s tras 4.096 tokens de contexto; el consumo medio es de 65 W, 0,37 J por token.

## Capacidades
- Generacion de texto conversacional a traves de plantilla de chat y endpoint compatible con OpenAI.
- Conversaciones multiturno mediante el endpoint de chat, con un `check` de prueba rapida (`--no-tools`).
- Razonamiento y respuesta a preguntas aritmeticas basicas (el ejemplo oficial consulta "What is 17 * 24?").
- Soporte de tool calling: el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de argumento y gestionan correctamente streams con listas y cadenas de parada.
- Capacidad de vision heredada del modelo base Qwen3-VL-2B-Instruct, aunque este checkpoint concreto anuncia el endpoint para prompts de texto.
- Gestion de flujos en streaming con ocultacion de cadenas de parada.
- Ejecucion mediante `tt-model pull` y `tt-model serve` con el gestor `tt-model-manager`.

## Casos de uso
- Asistente conversacional local de baja potencia: permite servir chat de texto sobre una unica chip Blackhole con 65 W medios, adecuado para entornos embebidos o prototipos donde no hay GPU NVIDIA.
- Automatizacion de agentes con tool calling: el bundle conserva tipos de argumento en las llamadas, lo que facilita integrarlo en un orquestador tipo OpenAI Chat Completions sin necesidad de parsear manualmente las respuestas.
- Evaluacion en hardware Tenstorrent: sirve como modelo de referencia para medicion de prefill y decodificacion (10.957 y 163,2 tok/s) y para comprobar kerneles de atencion en contexto largo (4.096 tokens).
- Pruebas de cuantizacion bfp8: al ser un export `bfp8-packed` de un modelo Qwen3-VL, resulta util para validar la calidad de la cuantizacion frente al checkpoint en fp16 en tareas de chat y razonamiento corto.
- Integracion en CI/CD de inferencia: el `check` con `--no-tools` y el arranque con `tt-model serve --port 20000` sirven como smoke test reproducible en pipelines que validen builds de kerneles o de la imagen TT-NN.
- Prototipos de asistentes en línea de comandos: el modelo de 2B tiene un perfil de latencia de 130-163 tok/s que permite respuestas interactivas en terminal sin necesidad de servidor remoto.
- Flujos de streaming para interfaces: el soporte de streaming con ocultacion de cadenas de parada permite construir interfaces que muestran tokens en tiempo real y limpian marcadores de fin de turno.

## Benchmarks y rendimiento
La model card reporta mediciones de rendimiento, no benchmarks de calidad.

| Metrica | Valor |
|---|---|
| Prefill, prompt de 512 tokens | 10.957 tok/s (rango 10.676-10.995) |
| Decode, 128 tokens desde el inicio | 163,2 tok/s (rango 163,1-163,2) |
| Decode, 128 tokens tras 4.096 tokens | 130,3 tok/s (rango 130,1-130,4) |
| Consumo medio en decode de 512 tokens | 65 W |
| Eficiencia energetica | 0,37 J por token |

Entorno de medida: TT-QuietBox 2 con una chip Blackhole p300c a 180 W de limite, `tensix-runner` y `tensix-kernels` v0.4.0, `ttnn 0.83.0`, un usuario, decodificacion trazada y CPU boost desactivado; mediana de tres ejecuciones sobre tres textos en prosa.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Para esos valores debe consultarse la ficha de `Qwen/Qwen3-VL-2B-Instruct`.

## Requisitos de hardware
- VRAM: no aplica; se ejecuta sobre chips Tenstorrent con memoria propia. En una chip Blackhole p300c de un TT-QuietBox 2 el consumo medio medido en decode es de 65 W.
- GPU recomendadas: el bundle esta pensado en exclusiva para Blackhole de Tenstorrent (etiquetas `blackhole`, `p150`, `quietbox2`); no se indica soporte para NVIDIA, AMD ni Apple Silicon.
- Cabe en hardware de consumo: si, sobre un TT-QuietBox 2 con chip Blackhole y x86-64 Linux, con 180 W de limite de chips.
- Despliegue: `tt-model-manager` (`tt-model pull ... --with-weights` y `tt-model serve ... --port 20000`), con `tensix-runner` y `tensix-kernels`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 10.957 tok/s de prefill en 512 tokens; 163,2 tok/s de decode a 128 tokens de contexto y 130,3 tok/s tras 4.096 tokens; 0,37 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-tt-model | 2B | no disponible (probado a 4.096) | 163,2 tok/s decode, 65 W, 0,37 J/token | Apache-2.0 | Hugging Face, bundle para Blackhole |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, pesos safetensors estandar |
| Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix | 2B | igual que el base | no disponible en la informacion proporcionada (es el origen del export bfp8) | Apache-2.0 | Hugging Face (`bfp8-packed/` en el commit `0fde0af240a9`) |

No se han identificado en la informacion proporcionada otros modelos comparables en la misma categoria de despliegue sobre Blackhole; para alternativas de 2B en GPU habria que consultar checkpoints especificos, datos no disponibles en esta busqueda.

## Limitaciones y advertencias
- Sesgos: no se documenta el perfil de idiomas ni el proceso de alineacion; al ser Apache-2.0, deben aplicarse las comprobaciones habituales de sesgo del modelo base Qwen3-VL-2B-Instruct.
- Alucinacion: el tamano de 2B tiene menor precision en tareas factuales y razonamiento complejo que modelos mayores; no se han publicado benchmarks de calidad en el bundle.
- Contexto: la ventana maxima exacta es no disponible en la informacion proporcionada; la unica evidencia es una prueba de decode tras 4.096 tokens con caida de rendimiento (130,3 tok/s frente a 163,2 tok/s).
- Idiomas: no disponible en la informacion proporcionada; debe revisarse la ficha del modelo base.
- Licencia: Apache-2.0 en codigo y pesos, con la obligacion de conservar avisos; no hay restricciones comerciales adicionales en la documentacion.
- Hardware: solo funciona en chip Blackhole sobre x86-64 Linux; no hay respaldo por GPU. El paquete depende de versiones fijadas de TT-NN 0.83.0 y SFPI 7.96.0 y de commits concretos de `tensix-runner` y `tensix-kernels`.
- Alcance del endpoint: la model card indica que el endpoint acepta prompts de texto en este checkpoint; la capacidad de vision del modelo base no se anuncia como operativa en este bundle.
- Naturaleza comunitaria: la model card declara que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas suyas.
- Actualizacion: el changelog de 2026-12-30 corrige tipos de argumento en tool calls, listas en streams, ocultacion de stop strings y deteccion de puerto ocupado; conviene re-descargar el bundle si se trabaja con la version anterior.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio Tenstorrent Tensix (origen del export bfp8): https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix/tree/0fde0af240a9bf866843cec6c6e83bb202f5aa2f/bfp8-packed
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-tt-model/
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq

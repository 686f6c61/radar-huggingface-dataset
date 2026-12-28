# zoeshao0425/codpula

## Resumen

Codpula es un repositorio de checkpoints publicado por el usuario zoeshao0425 (sin afiliación institucional indicada) que contiene adaptadores LoRA y circuitos probabilísticos para cuatro modelos de lenguaje de difusión discretos: Dream-v0-Instruct-7B, LLaDA-8B-Instruct, LLaDA2.0-mini y SDAR-8B-Chat-b16. No es un modelo base, sino un conjunto de componentes auxiliares (LoRA en formato PEFT con r = 128, circuitos `.jpc` de la librería pyjuice y routers de compuerta) que deben cargarse junto a los pesos originales, que no se distribuyen en este repositorio.

El método propietario, denominado Codpula, combina un adaptador LoRA sobre el modelo de difusión con un circuito probabilístico que modela dependencias entre tokens, en dos variantes: Codpula (Input) y Codpula (Input + Sum), esta última con un router entrenado que decide la combinación. Se proporcionan variantes especializadas en código y matemáticas, además de líneas base CE-SFT (solo entropía cruzada) y CoDD (circuito sobre el modelo base congelado) para comparación.

Su relevancia radica en que aplica circuitos probabilísticos tractables a modelos de difusión de lenguaje, una familia alternativa a los transformers autorregresivos, y lo hace de forma ligera sobre pesos congelados. El repositorio ocupa 15,3 GB y se publica bajo licencia MIT, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (r = 128, formato PEFT) + circuito probabilístico (pyjuice) + router opcional, sobre modelos de difusión discreta (Dream-v0-Instruct-7B, LLaDA-8B-Instruct, LLaDA2.0-mini, SDAR-8B-Chat-b16) |
| Parametros totales | No disponible (no se indica el número de parámetros de los LoRA ni el tamaño de los circuitos; los modelos base tienen 7B y 8B) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en safetensors para LoRA y `.jpc` para circuitos; no se indica cuantización) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptadores LoRA PEFT), `.jpc` (circuito probabilístico pyjuice), `.pt` (`torch.save` para el router) |

Detalle de variantes Codpula:

| Carpeta | Modelo base | Dominio | Metodo | `--arm` | Tamano |
|---|---|---|---|---|---|
| `codpula/sdar-8b-code-input` | JetLM/SDAR-8B-Chat-b16 | codigo | Codpula (Input) | `codd2.0` | 2,03 GB |
| `codpula/sdar-8b-code-input-sum` | JetLM/SDAR-8B-Chat-b16 | codigo | Codpula (Input + Sum) | `codd2.0_gate` | 2,03 GB |
| `codpula/llada2-mini-math-input` | inclusionAI/LLaDA2.0-mini | matematicas | Codpula (Input) | `codd2.0` | 0,78 GB |
| `codpula/dream-7b-code-input` | Dream-org/Dream-v0-Instruct-7B | codigo | Codpula (Input) | `codd2.0` | 0,85 GB |
| `codpula/dream-7b-code-input-sum` | Dream-org/Dream-v0-Instruct-7B | codigo | Codpula (Input + Sum) | `codd2.0_gate` | 0,86 GB |
| `codpula/dream-7b-math-input` | Dream-org/Dream-v0-Instruct-7B | matematicas | Codpula (Input) | `codd2.0` | 0,85 GB |
| `codpula/dream-7b-math-input-sum` | Dream-org/Dream-v0-Instruct-7B | matematicas | Codpula (Input + Sum) | `codd2.0_gate` | 0,86 GB |
| `codpula/llada1-8b-math-input-sum` | GSAI-ML/LLaDA-8B-Instruct | matematicas | Codpula (Input + Sum) | `codd2.0_gate` | 1,61 GB |
| `codpula/llada1-8b-code-input-sum` | GSAI-ML/LLaDA-8B-Instruct | codigo | Codpula (Input + Sum) | `codd2.0_gate` | 1,61 GB |

Lineas base incluidas: `sdar-8b-code-ce-sft` (1,40 GB), `llada2-mini-math-ce-sft` (0,13 GB), `llada2-mini-math-codd1` (0,65 GB), `dream-7b-code-ce-sft` (0,22 GB), `dream-7b-code-codd1` (0,63 GB), `dream-7b-math-ce-sft` (0,22 GB) y `dream-7b-math-codd1` (0,63 GB).

## Arquitectura y entrenamiento

Los modelos subyacentes son difusión discreta de lenguaje: generan tokens mediante un proceso iterativo de eliminación de ruido en lugar de decodificación autorregresiva. Sobre esos pesos congelados, Codpula añade tres piezas que se cargan conjuntamente: un adaptador LoRA de rango 128 en formato PEFT, un circuito probabilístico en fichero `.jpc` de pyjuice que modela dependencias entre bloques de tokens, y, en la variante Input + Sum, un router de compuerta (`torch.save`) que reparte la combinación entre la señal de entrada y la suma.

La innovación principal es precisamente el circuito probabilístico tractable, aplicado como corrección sobre el modelo de difusión en dos formulaciones: `codd2.0` (Input) y `codd2.0_gate` (Input + Sum con router). Los circuitos se compilan en dispositivo CUDA mediante `pyjuice.load` y operan con bloques de 32 tokens para Dream, LLaDA-8B-Instruct y LLaDA2.0-mini, y de 16 tokens para SDAR (que requiere un directorio de modelo parcheado construido con `python -m codpula.backbones.sdar.build_model_dir --repo JetLM/SDAR-8B-Chat-b16 --block-size 16`). El bloque usado en el circuito debe coincidir con el usado en decodificación.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. Las líneas base CE-SFT corresponden a adaptadores LoRA entrenados solo con pérdida de entropía cruzada, y las CoDD a circuitos sobre el modelo base congelado sin adaptador.

## Capacidades

- Adaptación de modelos de difusión discreta al dominio de código y de matemáticas mediante LoRA de rango 128.
- Corrección probabilística de las predicciones del modelo base mediante circuitos tractables (pyjuice) con bloques de 32 o 16 tokens.
- Combinación adaptativa de señales mediante un router de compuerta entrenado (variante Input + Sum).
- Evaluación estandarizada a través de `eval.py`, que valida la correspondencia entre el brazo (`--arm`) y los checkpoints cargados.
- Verificación de integridad de ficheros mediante `MANIFEST.sha256` (`sha256sum -c MANIFEST.sha256`).
- No se documentan capacidades de tool calling, agentes, visión, audio, modo de razonamiento explícito ni multilingüismo.

## Casos de uso

- Evaluación comparativa de métodos de corrección sobre modelos de difusión: usar las variantes Codpula frente a las líneas base CE-SFT y CoDD bajo el mismo `eval.py`, `--backbone` y `--task`, lo que permite medir el efecto aislado del circuito y del router.
- Generación de código asistida sobre SDAR-8B: desplegar `codpula/sdar-8b-code-input` o `-input-sum` con el modelo base parcheado a block size 16 y el circuito de 16 tokens, para aprovechar el dominio de código de SDAR en tareas de autocompletado.
- Resolución de problemas matemáticos con Dream-v0-Instruct-7B: cargar `dream-7b-math-input` (0,85 GB) o `-input-sum` (0,86 GB) como complemento ligero sobre el modelo base para mejorar tareas aritméticas y de razonamiento numérico.
- Investigación en circuitos probabilísticos tractables: usar los ficheros `.jpc` de pyjuice con `pyjuice.load` en CUDA como objeto de estudio para analizar cómo un circuito modela dependencias entre bloques y cómo interfiere con el proceso de difusión.
- Experimentos con后背bones ligeros: `llada2-mini-math-input` (0,78 GB) sobre LLaDA2.0-mini es la variante de menor huella y sirve para validar pipelines antes de escalar a modelos de 8B.
- Comparación de estrategias de adaptación: entrenar nuevas líneas base CE-SFT y CoDD con la misma receta y contrastarlas con Codpula para aislar la contribución del router frente al circuito puro.
- Reproducción de resultados con verificación de integridad: entornos de investigación que exijan trazabilidad de ficheros pueden validar el `MANIFEST.sha256` antes de cargar adaptadores y circuitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los modelos base tienen 7B y 8B parámetros, por lo que las variantes en `bf16` suelen rondar 16 GB de VRAM, pero este dato no se indica en la información proporcionada.
- Componentes adicionales: los adaptadores LoRA y circuitos de Codpula ocupan entre 0,78 GB y 2,03 GB según la variante; las líneas base van de 0,13 GB a 1,40 GB.
- Compilación de circuitos: requiere dispositivo CUDA (``pyjuice.load`` compila en GPU).
- GPU recomendadas: no disponible. No se especifican modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no disponible explícitamente. Los modelos base de 7B-8B podrían ajustarse en GPUs de consumo con cuantización, pero la información no lo confirma.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El flujo documentado es el script `eval.py` con los flags `--backbone`, `--arm`, `--task`, `--lora`, `--pc` y `--router`.
- Dependencias exactas: torch 2.9.1, transformers 4.57.1, peft 0.18.1, lm_eval 0.4.13.dev0 y pyjuice desde `https://github.com/Tractables/pyjuice` en el commit `f6da397d`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Codpula (este repo) | CE-SFT (linea base) | CoDD (linea base) |
|---|---|---|---|
| Que es | LoRA + circuito + router opcional sobre modelos de difusion | LoRA entrenado solo con entropia cruzada | Circuito sobre modelo base congelado, sin adaptador |
| Modelos base | Dream-7B, LLaDA-8B, LLaDA2.0-mini, SDAR-8B | Dream-7B, LLaDA2.0-mini, SDAR-8B | Dream-7B, LLaDA2.0-mini |
| Dominios | Codigo y matematicas | Codigo y matematicas | Codigo y matematicas |
| Tamano de ficheros | 0,78-2,03 GB | 0,13-1,40 GB | 0,63-0,65 GB |
| Licencia | MIT | MIT | MIT |
| Router de compuerta | Si (variantes Input + Sum) | No | No |

No se dispone de datos comparativos con otros modelos externos de la misma categoría (otros adaptadores LoRA o circuitos para difusión discreta) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos base; es obligatorio descargar Dream-v0-Instruct-7B, LLaDA-8B-Instruct, LLaDA2.0-mini o SDAR-8B-Chat-b16 de sus repositorios originales, con sus respectivas licencias.
- Todos los componentes de una variante deben cargarse juntos: LoRA, circuito `.jpc` y, si aplica, router. Cargar solo parte de ellos produce resultados inválidos.
- El bloque del circuito debe coincidir con el usado en decodificación (32 tokens en Dream, LLaDA1 y LLaDA2-mini; 16 en SDAR). Una discrepancia invalida la generación.
- SDAR exige un directorio de modelo parcheado generado una sola vez; no funciona sobre el repositorio original sin ese paso.
- `sdar-8b-code-input` incluye un router con capa de salida a cero; su README indica cómo cargarlo correctamente.
- El modelo no documenta idiomas soportados ni longitud de contexto, por lo que no se puede garantizar comportamiento multilingüe ni ventanas largas.
- 0 descargas y 0 likes en el momento de la consulta, con fecha de creación del 25 de diciembre de 2026: es un artefacto de investigación muy reciente y sin adopción demostrada.
- No hay resultados publicados de benchmarks, así que el rendimiento frente a alternativas no se puede verificar con las fuentes disponibles.
- Riesgo de alucinación y sesgos: no evaluados de forma específica en la información disponible; los modelos base de difusión de lenguaje pueden producir contenido incoherente en generaciones iterativas mal calibradas.
- El uso comercial está permitido por la licencia MIT del repositorio de adaptadores, pero conviene revisar las licencias de los modelos base y de pyjuice antes de producción.
- Fijar versiones exactas (torch 2.9.1, transformers 4.57.1, peft 0.18.1, commit `f6da397d` de pyjuice) es necesario para reproducir el comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zoeshao0425/codpula
- Modelo base Dream-v0-Instruct-7B: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Modelo base LLaDA-8B-Instruct: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Modelo base LLaDA2.0-mini: https://huggingface.co/inclusionAI/LLaDA2.0-mini
- Modelo base SDAR-8B-Chat-b16: https://huggingface.co/JetLM/SDAR-8B-Chat-b16
- Libreria pyjuice: https://github.com/Tractables/pyjuice (commit `f6da397d`)
- Codigo de evaluacion (`eval.py`): no disponible como enlace directo en la informacion proporcionada.

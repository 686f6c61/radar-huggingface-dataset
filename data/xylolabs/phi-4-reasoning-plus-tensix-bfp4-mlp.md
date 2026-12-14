# Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs, orientada especificamente a la ejecucion sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion de los pesos originales de Microsoft reempaquetados en formatos de coma flotante por bloques (block floating point) que el hardware Tensix puede consumir directamente a traves del runtime tt-metal/ttnn.

La relevancia de esta publicacion es de infraestructura: permite desplegar un modelo de razonamiento de la familia Phi-4 en hardware de Tenstorrent sin pasar por una conversion manual de pesos. El paquete incluye unicamente una carpeta (`bfp4-packed/`), con las capas MLP en bfloat4_b, las capas de atencion en bfloat8_b y el resto de pesos en bf16, almacenados como tiles Tensix. El repositorio ocupa 11,0 GB.

El modelo base, Phi-4-reasoning-plus, es un transformer denso de Microsoft especializado en razonamiento de cadena larga. Esta ficha describe la version cuantizada de Xylolabs; los detalles de arquitectura, entrenamiento y capacidades del modelo original se recogen a partir de la informacion disponible del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning-plus); pesos reempaquetados como tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; resto en bf16 (block floating point) |
| Idiomas soportados | ingles (segun metadatos; la referencia de calibracion KL incluye ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors y tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no es un checkpoint Transformers directo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo denso Phi-4-reasoning-plus de Microsoft, un transformer especializado en razonamiento de cadena larga. Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento en formato block floating point adaptada a las unidades Tensix: las capas MLP se comprimen a bfloat4_b, las capas de atencion se mantienen en bfloat8_b y el resto de componentes permanece en bf16. Los pesos se almacenan como bytes de tiles TT-NN, no como tensores estandar de PyTorch.

El autor reporta una divergencia media de KL respecto a BF16 de 0,0211821047483, calculada sobre 14.528 posiciones de una referencia de 16 secuencias en ingles y coreano. Esta metrica cuantifica cuanto se desvia la distribucion de salida de la version cuantizada respecto al modelo en bf16. No se documentan en la informacion disponible detalles sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni procesos de RLHF/DPO de la version original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-reasoning-plus.
- Razonamiento de cadena larga orientado a matematicas y problemas logicos.
- Generacion de codigo (capacidad del modelo base; no verificada especificamente en la version cuantizada).
- Ejecucion sobre NPU Tenstorrent mediante el runtime tensix-runner.
- Desempaquetado a un checkpoint bf16 para su uso con Transformers.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta version.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es de texto.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite ejecutar Phi-4-reasoning-plus en NPU Tensix (por ejemplo, TT-QuietBox) usando tensix-runner, sin conversion manual de pesos.
- Inferencia de razonamiento en entornos con aceleradores dedicados: util para equipos que ya operan infraestructura Tenstorrent y quieren un modelo de razonamiento listo para cargar.
- Evaluacion de cuantizacion BFP4: sirve como referencia para medir el impacto de bfloat4_b en MLP frente a bf16, usando la metrica KL reportada.
- Prototipado de pipelines de razonamiento: al poder desempaquetarse a bf16, permite validar comportamiento en Transformers antes de mover la carga a la NPU.
- Investigacion en eficiencia de hardware: util para estudiar el equilibrio entre precision (bf4/bf8) y calidad de salida en aceleradores de bloque flotante.
- Pruebas de integracion de runtimes: sirve para verificar versiones de tensix-runner (requiere e4361257 o posterior) en pipelines de CI de infraestructura.

## Benchmarks y rendimiento

La model card reporta una unica metrica de fidelidad de cuantizacion, no benchmarks de tareas estandar:

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 (16 secuencias, ingles/coreano) |
| Tamano empaquetado | 11,04 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco hay resultados de rendimiento en Blackhole (TT-QuietBox 2) segun la propia model card.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix; requiere tensix-runner e4361257 o posterior.
- VRAM estimada para GPU: no disponible; el formato esta pensado para NPU Tensix, no para CUDA.
- GPU recomendadas: no aplica para el formato empaquetado; tras desempaquetar a bf16, el modelo base requeriria hardware acorde a su tamano (no especificado).
- Compatibilidad con GPU de consumo: no disponible para el formato empaquetado.
- Opciones de despliegue: tensix-runner (nativo); desempaquetado a bf16 mediante `tensix_bfp.packed` para uso con Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP | no disponible | no disponible | Tiles Tensix BFP4/BFP8 | MIT | NPU Tenstorrent |
| microsoft/Phi-4-reasoning-plus (original) | no disponible | no disponible | safetensors bf16 | MIT | GPU/CPU |
| Otras cuantizaciones de Phi-4-reasoning-plus | no disponible | no disponible | GGUF/AWQ/GPTQ (segun variante) | MIT | GPU/CPU |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada. La diferencia clave frente al original es el formato de pesos y el hardware objetivo, no el modelo en si.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a bf16 (KL medio de 0,0212); la calidad puede degradarse en tareas sensibles a la precision.
- El formato empaquetado solo es utilizable con tensix-runner y hardware Tensix; no es un checkpoint Transformers directo.
- Para usar con Transformers hay que desempaquetar a bf16, lo que elimina el ahorro de memoria del formato cuantizado.
- Idiomas: los metadatos declaran solo ingles; el soporte multilingue no esta garantizado.
- Riesgo de alucinacion inherente al modelo base; no cuantificado en esta version.
- No hay resultados de rendimiento en Blackhole (TT-QuietBox 2) publicados.
- Dependencia de version concreta del runtime (e4361257 o posterior); versiones anteriores pueden no cargar los pesos.
- Licencia MIT, igual que el modelo original; se permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios registrados.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)

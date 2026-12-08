# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitectura NPU). No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo conjunto de pesos del modelo base de Microsoft, transformado mediante un esquema de cuantizacion en bloque de coma flotante (block floating point, BFP) y empaquetado en formatos nativos de la pila tt-metal/ttnn.

El modelo base Phi-4-mini-reasoning es un transformer denso de aproximadamente 4.450 millones de parametros, especializado en razonamiento paso a paso y matematicas, con licencia MIT. Esta version conserva esa licencia y anade artefactos de despliegue para hardware Tensix, con una carpeta `bfp4/` que empaqueta las capas MLP en `bfloat4_b`, las capas de atencion en `bfloat8_b` y el resto en bf16.

Su relevancia es de nicho pero practica: permite ejecutar un modelo de razonamiento de 4,45B en NPUs Tenstorrent con una huella empaquetada de 3,444 GB, frente a los ~8,9 GB del repositorio completo, lo que reduce los requisitos de memoria y facilita el despliegue en aceleradores de borde y servidores con tarjetas Tensix. La model card reporta una divergencia media de KL frente a BF16 de 1,162884 sobre 16.192 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/Phi-4-mini-reasoning) |
| Parametros totales | 4.450.618.368 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en bf16; block floating point |
| Idiomas soportados | Ingles (segun model card); evaluacion KL incluye coreano |
| Licencia | MIT (modelo base y pesos); scripts `pack_tensix.py` y `verify_grid.py` bajo Apache-2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn); tamano empaquetado 3,444 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base microsoft/Phi-4-mini-reasoning: un transformer denso de 4,45B parametros con atencion multi-cabeza estandar. Xylolabs no reentrena el modelo; aplica un proceso de cuantizacion post-entrenamiento denominado tensix-bfp-gptq (repositorio publico en GitHub), que convierte los pesos a formatos de coma flotante en bloque propios de Tenstorrent. La innovacion tecnica reside en el esquema de cuantizacion por capas: las proyecciones MLP se empaquetan en `bfloat4_b` (4 bits con exponente compartido por bloque), las proyecciones de atencion en `bfloat8_b` (8 bits) y el resto de tensores permanecen en bf16, buscando un equilibrio entre compresion y fidelidad numerica.

El repositorio incluye utilidades para empaquetar matrices individuales (`pack_tensix.py`) y verificar la rejilla de cuantizacion (`verify_grid.py`), asi como un round-trip opcional con `--device` para validar la conversion sobre hardware Tensix real. La evaluacion de calidad se realiza mediante divergencia KL frente a BF16 sobre 16.192 posiciones de WikiText-2 (ingles) y Wikipedia en coreano. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredadas del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas con cadenas de pensamiento (el modelo base usa etiquetas think).
- Generacion de codigo y tareas de programacion basicas.
- Inferencia en ingles como idioma principal declarado.
- Despliegue sobre NPUs Tenstorrent Tensix mediante ttnn y tt-forge.
- Compatibilidad con la API de transformers (`AutoModelForCausalLM`) en modo bf16 para validacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPUs Tensix usando ttnn, lo que permite aprovechar aceleradores de Tenstorrent en lugar de GPUs convencionales para cargas de razonamiento.
- Despliegue en entornos con memoria limitada: la carpeta `bfp4/` ocupa 3,444 GB empaquetados, frente a los ~8,9 GB del repo completo, lo que facilita su alojamiento en dispositivos de borde o servidores con DRAM restringida.
- Validacion de pipelines de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar la fidelidad numerica del empaquetado antes de desplegar, util para equipos que integran modelos cuantizados en produccion.
- Razonamiento matematico asistido: al heredar las capacidades del modelo base, puede emplearse para resolver problemas paso a paso en entornos educativos o de analisis, siempre que se acepte el idioma ingles como principal.
- Prototipado de investigacion en NPUs: sirve como banco de pruebas para estudiar el impacto de BFP4 en la calidad de modelos de razonamiento, midiendo KL frente a BF16.
- Generacion de codigo en herramientas internas: puede integrarse en asistentes de desarrollo para autocompletado o explicacion de fragmentos, con la cautela de que la cuantizacion BFP4 puede degradar la precision en tareas sensibles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 3,444 GB |
| Divergencia media KL a BF16 | 1,162884 |
| Posiciones evaluadas | 16.192 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa con variantes rivales, pero su contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM/DRAM estimada: la carpeta `bfp4/` empaquetada ocupa 3,444 GB; el repo completo pesa 8,9 GB (incluye pesos bf16 y artefactos auxiliares).
- Hardware objetivo: NPUs Tenstorrent Tensix (pila tt-metal, ttnn, tt-forge).
- GPU convencionales: la model card muestra ejecucion en bf16 con `device_map="auto"` mediante transformers, por lo que puede cargarse en GPUs con al menos ~9 GB de memoria en bf16; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Opciones de despliegue: transformers (bf16), ttnn/tt-metal para Tensix; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 | 4,45B | No disponible | MIT | safetensors BFP4 para Tensix | Cuantizacion de Phi-4-mini-reasoning; KL 1,162884 vs BF16 |
| microsoft/Phi-4-mini-reasoning | 4,45B | No disponible | MIT | safetensors bf16 | Modelo base original; referencia de calidad |
| Otras cuantizaciones del modelo base (GGUF, AWQ, etc.) | 4,45B | No disponible | MIT | GGUF / bf16 | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce perdida de fidelidad numerica: la divergencia KL media de 1,162884 frente a BF16 puede degradar tareas de razonamiento fino o generacion de codigo sensible.
- El idioma principal declarado es el ingles; el coreano solo aparece en la evaluacion KL, no como idioma oficialmente soportado.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no asumir que el modelo base las herede sin verificacion.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion en capas MLP a 4 bits.
- La licencia MIT permite uso comercial, pero los scripts de empaquetado (`pack_tensix.py`, `verify_grid.py`) estan bajo Apache-2.0, con condiciones distintas.
- El modelo esta optimizado para hardware Tenstorrent; su uso en GPUs convencionales requiere cargar los pesos en bf16, perdiendo la ventaja de compresion.
- No se dispone de informacion sobre sesgos especificos ni sobre la longitud de contexto efectiva tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md

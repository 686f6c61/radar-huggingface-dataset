# Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit

## Resumen

Llama-3.2-3B-Instruct-MLX-8bit es una cuantizacion de 8 bits del modelo meta-llama/Llama-3.2-3B-Instruct publicada por Xylolabs, preparada especificamente para ejecutarse con la libreria MLX de Apple en chips Apple Silicon. El modelo base es un transformer decoder-only de 3B parametros de la familia Llama 3.2, ajustado para instrucciones y conversacion por Meta AI, con una ventana de contexto de 128K tokens en su version original.

El aporte de esta ficha es la cuantizacion: los pesos pesan 3.414 GB en lugar de los aproximadamente 6.4 GB del BF16, y segun el autor mantienen un 98.2 % de acuerdo Top-1 con BF16 y una divergencia KL media de 0.0015 sobre WikiText-2, chat y prosa reservada. El autor indica que los pesos caben junto con un contexto de 32K en 16 GB de memoria unificada.

Es relevante para desarrolladores que trabajan en macOS o en hardware Apple Silicon (M1, M2, M3, M4) y necesitan desplegar localmente un modelo de 3B con calidad cercana a BF16 sin conversion manual, usando `mlx-lm`. El repositorio tiene 341 descargas y 0 likes en el momento de la consulta, con fecha de actualizacion de 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K en el modelo base; el autor indica 32K utiles en 16 GB de memoria unificada para esta version |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible en la informacion proporcionada (Llama 3.2 base soporta oficialmente 8 idiomas segun Meta, pero no consta en esta ficha) |
| Licencia | Llama 3.2 Community License y Acceptable Use Policy de Meta |
| Formato de pesos | safetensors para MLX (libreria `mlx`) |
| Tamano de pesos | 3.414 GB (repo de 3.4 GB) |
| Relacion con el modelo base | Cuantizado a partir de meta-llama/Llama-3.2-3B-Instruct |
| Libreria de inferencia | mlx-lm |

## Arquitectura y entrenamiento

El modelo base Llama-3.2-3B-Instruct es un transformer decoder-only de la familia Llama 3.2 de Meta AI, entrenado con datos hasta diciembre de 2023 y ajustado con tecnicas de alineacion supervisada y preferencia para uso conversacional y de instrucciones. La model card de este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF, DPO u otro metodo de alineacion; por tanto esos datos son no disponibles.

Lo especifico de este repositorio es la conversion a MLX y la cuantizacion a 8 bits realizada por Xylolabs, con metodos y notas en el archivo NOTICE del propio repo. El autor documenta la comparativa de fidelidad frente a BF16 en BENCHMARKS.md, donde tambien compara con archivos de otros publicadores. Para el caso de 8 bits, la divergencia KL media es 0.0015 y el acuerdo Top-1 es del 98.2 %, lo que indica una degradacion muy baja en la distribucion de probabilidades del siguiente token. No se menciona ninguna innovacion arquitectonica adicional (attention lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto en modo instrucciones y conversacional, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones multiples propias del ajuste Instruct de Llama 3.2 3B.
- Soporte multilingue: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el ejemplo de la model card menciona lanzar el modelo via un agente de codigo, pero no atribuye capacidades de agente al modelo).
- Modo de pensamiento (thinking): no disponible; no se mencionan etiquetas think en la model card.
- Vision, audio u otras modalidades: no disponibles.
- Ejecucion local en Apple Silicon mediante `mlx-lm` con un comando de generacion.

## Casos de uso

- Asistente conversacional local en macOS: con un comando `mlx_lm.generate` el modelo se ejecuta sobre memoria unificada del Mac, util para prototipar asistentes privados sin enviar datos a la nube.
- Generacion de texto en aplicaciones de escritorio para Apple Silicon: el formato MLX y el tamano de 3.414 GB permiten integrar inferencia dentro de apps nativas sin depender de un servidor externo.
- Chatbot de atencion al cliente con contexto medio: los 32K tokens utiles indicados por el autor permiten mantener conversaciones de varios turnos con historial e instrucciones de sistema.
- Resumen y reescritura de documentos: tareas de comprension breve con prompts contextuados, aprovechando la calidad casi BF16 (98.2 % Top-1, KL 0.0015).
- Prototipado rapido en investigacion: permite comparar el comportamiento de Llama 3.2 3B frente a BF16 en Mac con un script minimo de `mlx-lm`.
- Base para ajustes o evaluaciones locales en Apple Silicon: al cargarse en `mlx-lm`, puede servir como punto de partida para LoRA o evaluaciones de fidelidad de cuantizacion.
- Evaluaciones de fidelidad de cuantizacion: el propio repo documenta KL y Top-1 frente a BF16, por lo que es util como referencia reproducible para medir como cuantizar Llama 3.2 3B afecta a las probabilidades.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a BF16 (KL media y acuerdo Top-1 sobre WikiText-2, chat y prosa reservada), no benchmarks estandar de MMLU, HumanEval o GSM8K.

| Variante | Tamano (GB) | Mean KL | Mean Top-1 |
|---|---:|---:|---:|
| Xylolabs 3-bit | 1.680 | 0.1044 | 84.8 % |
| Xylolabs 4-bit | 1.850 | 0.0433 | 89.5 % |
| Xylolabs 6-bit | 2.766 | 0.0025 | 97.4 % |
| **Xylolabs 8-bit** | 3.414 | 0.0015 | 98.2 % |

El autor indica que las variantes de 3 y 4 bits estan por debajo de 4.5 bits por peso. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Pesos en 8 bits: 3.414 GB. El autor indica explicitamente que estos pesos caben con una ventana de 32K en 16 GB de memoria unificada.
- Plataforma objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante `mlx-lm`.
- En un Mac con 16 GB de memoria unificada caben pesos y KV cache para 32K de contexto; para 128K completos se necesitaria mas memoria, si bien esa cifra no esta documentada en la ficha del autor.
- No esta pensado para GPUs NVIDIA (la cuantizacion es de MLX, no GGUF ni safetensors compatibles con vLLM o TGI).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integracion en apps Mac y en entornos de desarrollo sobre Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Alternativas de la misma familia publicadas por el mismo autor: 3-bit (1.680 GB), 4-bit (1.850 GB) y 6-bit (2.766 GB) para entornos con menos memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3B (no verificado) | 8 bits MLX | 3.414 GB | 32K utiles en 16 GB | Llama 3.2 Community License | Apple Silicon (mlx-lm) |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3B (no verificado) | 4 bits MLX | 1.850 GB | No disponible | Llama 3.2 Community License | Apple Silicon (mlx-lm) |
| Xylolabs Llama-3.2-3B-Instruct-MLX-6bit | 3B (no verificado) | 6 bits MLX | 2.766 GB | No disponible | Llama 3.2 Community License | Apple Silicon (mlx-lm) |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3B | BF16 | ~6.4 GB (estimado no verificado) | 128K | Llama 3.2 Community License | GPU generica, CPU, Apple Silicon |

Fidelidad comparada frente a BF16: 98.2 % Top-1 (8-bit), 97.4 % (6-bit), 89.5 % (4-bit) y 84.8 % (3-bit). No se dispone de comparativas con cuantizaciones GGUF de otros publicadores dentro de la informacion proporcionada, aunque el repo remite a BENCHMARKS.md para esa comparacion.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo en la documentacion proporcionada; hereda los sesgos del Llama 3.2 3B Instruct base.
- Riesgo de alucinacion: propio de un modelo de 3B parametros; la ficha del autor no documenta evaluaciones de factualidad.
- La cuantizacion de 8 bits introduce una divergencia KL media de 0.0015 frente a BF16, inferior a la de otras variantes pero no nula.
- La ventana de contexto practica en hardware de 16 GB se limita a 32K segun el autor; 128K del modelo base podria no caber en equipos con memoria unificada reducida.
- Restricciones de licencia: aplica la Llama 3.2 Community License y la Acceptable Use Policy de Meta; el uso comercial esta permitido bajo los terminos de esa licencia, que exige mostrar "Built with Llama" y otras obligaciones.
- Compatibilidad limitada a Apple Silicon y a la libreria `mlx-lm`; no se puede cargar directamente en vLLM, TGI, llama.cpp ni Ollama.
- No hay informacion sobre tool calling, capacidad de agente ni idiomas soportados en la informacion proporcionada; no asumir su disponibilidad sin validar.
- El repositorio tiene 0 likes y 341 descargas, y el recuento de parametros no esta verificado; en produccion conviene validar la fidelidad frente a BF16 en el dominio concreto de uso antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Repositorio de metodos y assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks comparados: archivo BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: archivo LICENSE.txt dentro del repositorio de Hugging Face
- Politica de uso aceptable: archivo USE_POLICY.md dentro del repositorio de Hugging Face

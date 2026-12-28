# ridloabelian/nusaedu-qwen3-8b-mlx-4bit

## Resumen
NusaEdu-8B v1.0 (MLX 4-bit for Apple Silicon) es una version cuantizada en formato MLX de 4 bits del modelo NusaEdu-8B v1.0, un modelo de lenguaje orientado a tutorizacion STEM en indonesio (curriculum Merdeka, examenes UTBK-SNBT, CPNS/PPPK) con verificacion simbolica mediante SymPy. Lo publica el autor ridloabelian como parte de su ecosistema NusaStack/NusaBench, y se obtiene fusionando el modelo base Qwen/Qwen3-8B con un adaptador LoRA especifico (ridloabelian/nusaqa-qwen3-8b-lora) y convirtiendo el resultado con mlx_lm.convert a cuantizacion afina de 4 bits con tamano de grupo 64.

El objetivo es ofrecer una variante ligera del modelo que pueda ejecutarse localmente en equipos Apple Silicon con memoria unificada moderada (~6 GB minimos), manteniendo capacidades conversacionales y de resolucion de problemas matematicos en indonesio e ingles. Es relevante para desarrolladores que despliegan modelos educativos en portatiles Mac sin GPU dedicada, y para investigadores que necesitan un checkpoint reproducible y verificable (incluye checksums SHA-256 y un smoke test de inferencia).

Al tratarse de una cuantizacion de un modelo base de 8 mil millones de parametros, hereda las caracteristicas del Qwen3-8B original y anade el ajuste especifico del adaptador LoRA NusaEdu. El repositorio ocupa 4,6 GB y ha registrado 58 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B; sin detalles adicionales en la informacion disponible) |
| Parametros totales | 8B (segun el identificador del modelo y el modelo base Qwen/Qwen3-8B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (se recomienda Mac de 16 GB o mas para contextos largos) |
| Tipos de cuantizacion | 4 bits afin MLX (q-bits=4, q-group-size=64); existe tambien una variante GGUF Q4_K_M publicada en otro repositorio |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX 4-bit affine |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B, un transformer autoregresivo de 8 mil millones de parametros publicado bajo licencia Apache-2.0. Sobre ese base se ha entrenado un adaptador PEFT LoRA (ridloabelian/nusaedu-qwen3-8b-lora) orientado a tutorizacion STEM y preparacion de examenes indonesios, con verificacion simbolica mediante SymPy segun la descripcion del autor. El adaptador se ha fusionado (merge_and_unload) con el modelo base y el conjunto resultante se ha convertido a formato MLX 4-bit usando mlx_lm.convert con q-bits=4 y q-group-size=64.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla si el modelo conserva el modo de razonamiento (etiquetas think) del Qwen3 original. Se asocia al conjunto de datos ridloabelian/nusaedu-bench (NusaBench 1.0, presentado como benchmarks "zero-leakage" en el informe tecnico arXiv:2612.31735), aunque no se ofrece en la model card informacion sobre la metodologia de evaluacion del adaptador.

## Capacidades
- Generacion de texto conversacional en indonesio e ingles, enfocada a explicaciones pedagogicas paso a paso.
- Resolucion de problemas matematicos y de fisica/quimica con verificacion simbolica (SymPy) segun la descripcion del autor.
- Tutorizacion preparatoria para examenes UTBK-SNBT y oposiciones CPNS/PPPK en Indonesia.
- Cobertura del curriculum Merakdeka STEM (segun el nombre y la descripcion del modelo; sin evaluacion publica disponible).
- Ejecucion local en Apple Silicon mediante MLX (mlx_lm.generate, mlx_lm.chat).
- Capacidades heredadas del Qwen3-8B base: generacion de codigo y razonamiento general (no verificadas especificamente en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Tutorizacion matematica paso a paso en indonesio: el modelo genera explicaciones detalladas de problemas de algebra, trigonometria y calculo orientadas a estudiantes que preparan UTBK, aprovechando el ajuste especifico sobre el LoRA NusaEdu.
- Preparacion de oposiciones CPNS/PPPK: permite generar preguntas, resolverlas y justificar las respuestas en indonesio, aunque no se han publicado metricas especificas del rendimiento en estas tareas.
- Prototipado de aplicaciones educativas en Mac sin GPU dedicada: al caber en aproximadamente 6 GB de memoria unificada, se puede integrar en aplicaciones de escritorio o notebooks locales mediante mlx-lm, evitando dependencias de la nube.
- Investigacion academica sobre modelos de bajo coste: investigadores que necesitan comparar modelos ajustados para educacion en lenguas con pocos recursos (indonesio) pueden usar este checkpoint como referencia reproducible.
- Evaluacion reproducible: la presencia de checksums.sha256 y mlx_smoke_test.txt facilita validar integridad y comportamiento basico antes de experimentos comparativos.
- Generacion de material didactico (ejercicios resueltos, explicaciones de conceptos STEM): util para docentes que quieren un borrador rapido de explicaciones en indonesio e ingles que luego revisan manualmente.
- Despliegue en entornos de investigacion sin PyTorch: el autor lo enmarca en una suite "zero-PyTorch" (MLX nativo y GGUF/Ollama alternativos), util para entornos Apple donde el stack PyTorch no es la via principal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona el conjunto ray/ridloabelian/nusaedu-bench (NusaBench 1.0) como benchmark asociado y el informe tecnico arXiv:2612.31735, pero no se proporcionan aqui los numeros obtenidos ni las metricas comparativas con otros modelos.

## Requisitos de hardware
- Memoria minima: aproximadamente 6 GB de memoria unificada en Apple Silicon segun la model card; se recomienda un Mac con 16 GB o mas para contextos largos.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA al estar en formato MLX; para uso en GPU NVIDIA se debe usar la variante GGUF publicada por el autor.
- Caben en GPU de consumo: si, en Mac con al menos 8 GB de memoria unificada (6 GB como minimo indicado por el autor), con margen para el sistema operativo.
- Opciones de despliegue: mlx-lm (mlx_lm.generate y mlx_lm.chat); alternativamente GGUF con llama.cpp u Ollama mediante el repositorio ridloabelian/nusaedu-qwen3-8b-gguf (Q4_K_M).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Integridad del checkpoint: se incluyen checksums.sha256 y mlx_smoke_test.txt para verificacion en el propio repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NusaEdu-8B v1.0 (MLX 4-bit) | 8B | no disponible | Apache-2.0 | MLX 4-bit safetensors | Ajuste LoRA educativo en indonesio sobre Qwen3-8B |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | Apache-2.0 | safetensors | Modelo base original; sin adaptacion a indonesio educativo |
| ridloabelian/nusaedu-qwen3-8b-lora | Adapter PEFT | heredado de Qwen3-8B | Apache-2.0 | LoRA safetensors | Adaptador sin cuantizar; requiere cargar el modelo base |
| ridloabelian/nusaedu-qwen3-8b-gguf | 8B (cuantizado Q4_K_M) | no disponible | Apache-2.0 | GGUF | Variante para llama.cpp/Ollama |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo cuantizado a 4 bits: puede perder precision numerica y calidad en tareas que requieran calculo exacto, especialmente en problemas simbolicos complejos.
- Orientado a un dominio concreto (educacion STEM en indonesio e ingles): su uso fuera de ese dominio o en otros idiomas (incluido espanol) no esta soportado explicitamente y puede degradar la calidad.
- Riesgo de alucinacion en resoluciones matematicas: aunque el autor menciona verificacion con SymPy durante la construccion, no hay evidencia en la informacion disponible de que todas las salidas del modelo esten validadas; cualquier uso en contexto educativo debe consumir las respuestas con supervisa humana.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; el modelo hereda los sesgos del Qwen3-8B base y los del dataset de ajuste.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de copyright y la licencia deben incluirse; conviene verificar el cumplimiento de los terminos del modelo base Qwen3-8B.
- Dependencia exclusiva de Apple Silicon para el uso con MLX: no ejecutable en GPUs NVIDIA/AMD con este formato; para otros entornos es necesario recurrir a la variante GGUF.
- Winndo de contexto no especificado: aunque se recomienda Mac de 16 GB para contextos largos, no se publica el numero maximo de tokens.
- El identificador del autor indica que el modelo esta en una fase temprana (0 likes, 58 descargas); no existe auditoria externa ni evaluacion independiente publicada en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Variante GGUF: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusaedu-playground
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Perfil del autor (Google Scholar): https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil del autor (ORCID): https://orcid.org/0009-0004-6302-5608

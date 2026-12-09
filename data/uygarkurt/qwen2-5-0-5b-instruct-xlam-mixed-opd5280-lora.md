# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd5280-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-opd5280-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se ha entrenado mediante destilación on-policy (OPD, on-policy distillation) para especializar al modelo en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes. El profesor congelado empleado en la destilación es Qwen/Qwen2.5-3B-Instruct, del que el alumno aprende a partir de las probabilidades por token sobre sus propias respuestas generadas.

El modelo resuelve un problema concreto: que un modelo muy pequeno (0,5B parametros) sea capaz de emitir llamadas a funciones con formato correcto y de rechazar peticiones cuando ninguna herramienta del contexto es aplicable, algo crítico en pipelines de agentes donde una llamada erronea rompe el flujo. La relevancia actual radica en que demuestra que con 5.280 actualizaciones de OPD y 2,2 horas de entrenamiento en una GPU de consumo se puede mejorar sustancialmente el comportamiento de tool calling de un modelo de 0,5B sin degradar su rendimiento general.

El repositorio contiene únicamente los pesos del adaptador (formato PEFT/safetensors), no el modelo completo, y debe cargarse sobre el modelo base original de Qwen. La model card reporta mejoras en precisión de llamada exacta (xLAM ETC) de 62,61% a 65,87% y en precisión de nombre de función (xLAM FNA) de 86,57% a 90,06%, a costa de una ligera caída en la detección de irrelevancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion, pero no se detalla) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2.5 con 0,5B parametros. Sobre él se aplica un adaptador LoRA entrenado con la libreria PEFT. El entrenamiento se realizó con Post-Training Lab y consistió en 5.280 actualizaciones de destilación on-policy (OPD) partiendo directamente del modelo instructivo base. En OPD, el alumno genera respuestas y aprende de las probabilidades por token que el profesor (Qwen/Qwen2.5-3B-Instruct, congelado) asigna a esas mismas secuencias, lo que alinea la distribución del alumno con la del profesor en el dominio de tool calling.

El dataset de entrenamiento es uygarkurt/xlam-tool-calling-mixed, orientado a llamadas a funciones estructuradas y a la abstención ante herramientas irrelevantes. El entrenamiento completo de OPD consumió 2,2 horas en una GPU de consumo, segun la model card. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO. La innovación principal es la aplicación de OPD a un modelo de 0,5B para tool calling en hardware de consumo, con evaluación específica de relevancia e irrelevancia de herramientas.

## Capacidades

- Generación de texto conversacional en ingles.
- Tool calling estructurado: emisión de llamadas a funciones con nombre y argumentos en formato correcto.
- Abstención ante herramientas irrelevantes: el modelo aprende a no invocar funciones cuando ninguna de las ofrecidas es aplicable.
- Razonamiento de un solo turno para selección de función y extracción de argumentos.
- Capacidades generales heredadas del modelo base: MMLU 41,94%, MATH-500 15,40%, IFEval 27,36% (prompt-level strict accuracy).
- Soporte multilingüe limitado al ingles segun la model card.
- No se documentan capacidades de visión, audio, modo thinking ni agentes multi-paso.

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el modelo puede decidir qué función invocar entre un conjunto ofrecido y abstenerse si ninguna encaja, lo que evita llamadas erroneas en pipelines de agentes con presupuesto de cómputo muy bajo.
- Extracción estructurada de parametros: dado un esquema de función y una consulta en lenguaje natural, genera los argumentos en JSON para su consumo por una API, aprovechando la precisión de nombre de función del 90,06% reportada.
- Clasificación de intención con abstención: en sistemas de soporte, el modelo puede etiquetar la intención del usuario y devolver "sin herramienta" cuando la consulta queda fuera del catálogo, reduciendo falsos positivos.
- Prototipado en GPU de consumo: al ser un adaptador sobre 0,5B, cabe en GPUs de gama baja y permite iterar sobre esquemas de herramientas sin infraestructura dedicada.
- Filtrado previo en cascada: usar este modelo como primera etapa para descartar consultas irrelevantes antes de invocar un modelo mayor, reduciendo coste por token.
- Evaluación de esquemas de tool calling: sirve como banco de pruebas para medir la calidad de definiciones de funciones (nombres, descripciones, parametros) antes de desplegarlas en producción.
- Educacion e investigación: reproduce un experimento de OPD documentado y citable, útil para estudiar destilación on-policy en modelos pequenos.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes). La primera fila es el modelo base Qwen2.5-0.5B-Instruct; la segunda, el adaptador OPD.

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-0.5B-Instruct (base) | — | 42,04% | 15,80% | 26,80% | 62,61% | 86,57% | 50,28% | 77,78% | 66,93% | — |
| OPD (este adaptador) | OPD 5.280 | 41,94% | 15,40% | 27,36% | 65,87% | 90,06% | 55,29% | 83,33% | 58,56% | 2,2 |

Notas de la model card: xLAM ETC es precisión exacta de llamada a herramienta; xLAM FNA es precisión del nombre de función. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el límite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa prompt-level strict accuracy. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA anade una fraccion minima. En cuantizacion de 4 bits el modelo base ronda los 0,3-0,5 GB, aunque no se documentan cuantizaciones especificas del adaptador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas. El entrenamiento OPD se completó en 2,2 horas en una GPU de consumo segun la model card, sin especificar el modelo exacto.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama requieren conversion previa del adaptador a GGUF (no documentada en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-xlam-mixed-opd5280-lora (este) | 0,5B + LoRA | no disponible | Especializado (xLAM ETC 65,87%, BFCL 55,29%) | no disponible | Hugging Face (adaptador) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun Qwen, no confirmado aqui) | Generico (xLAM ETC 62,61%, BFCL 50,28%) | Apache 2.0 (segun Qwen, no confirmado aqui) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens (segun Qwen, no confirmado aqui) | Generico, mayor capacidad | Apache 2.0 (segun Qwen, no confirmado aqui) | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores LoRA comparables en la informacion proporcionada para una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- El adaptador degrada ligeramente la deteccion de irrelevancia (de 66,93% a 58,56%), por lo que puede invocar herramientas en casos en que deberia abstenerse; conviene validar en produccion.
- Ligera caida en MMLU (42,04% a 41,94%) y MATH-500 (15,80% a 15,40%): el modelo no es adecuado para razonamiento matemático complejo.
- IFEval de 27,36% indica cumplimiento de instrucciones limitado; no es fiable para tareas que exijan seguir formatos estrictos fuera del tool calling.
- Riesgo de alucinacion inherente a un modelo de 0,5B: puede inventar nombres de funciones o argumentos fuera del esquema ofrecido.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador; verificar antes de desplegar en producción.
- El repositorio solo contiene el adaptador; es obligatorio cargar el modelo base Qwen2.5-0.5B-Instruct.
- Las evaluaciones xLAM usan un limite de prompt de 640 tokens y omiten 743 ejemplos, lo que puede sesgar los resultados hacia consultas cortas.
- Los benchmarks son agregados propios del estudio y no directamente comparables con cifras oficiales de otros papers.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd5280-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1

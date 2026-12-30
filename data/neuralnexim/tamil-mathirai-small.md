# NeuralNexim/tamil-mathirai-small

## Resumen
tamil-mathirai-small es un modelo de lenguaje base de 62 millones de parámetros desarrollado por NeuralNexim, entrenado desde cero con 2,45 mil millones de tokens de tamil. Su diseño es monolítico y monolingüe: tokenizador propio y arquitectura Llama adaptada al tamil antes que al inglés, lo que le permite completar texto de noticias y web con fluidez sin recurrir a modelos multilingües mucho más grandes.

El modelo es de tipo "raw-completion": predice continuaciones de un texto dado y no incorpora ajuste por instrucciones ni plantilla de chat. Su relevancia actual radica en ser una alternativa abierta, ligera (76 MB en cuantización q8_0) y auditables para la investigación y el despliegue en entornos sin GPU, ahora que la gran mayoría de los LLM públicos de calidad son propietarios o requieren infraestructura considerable.

Su tokenizador Unigram de 48.036 tokens mantiene cada akshara tamil intacta (1,61 tokens por palabra en su conjunto de evaluación), lo que reduce el desperdicio de contexto y mejora el aprovechamiento de sus 1.024 tokens de ventana. La licencia Apache-2.0 y la publicación de las fuentes de entrenamiento lo convierten en un punto de partida economicamente viable para adaptación a dominios concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de estilo Llama: 12 capas, hidden size 512, 8 cabezas, SwiGLU (1.365), RoPE, embeddings atados |
| Parametros totales | 62.349.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | q8_0 (GGUF, 76 MB), f16 (127 MB) |
| Idiomas soportados | tamil (ta), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

Otros datos relevantes: tokenizador Unigram de 48.036 tokens (`hf_pua`), con fertilidad de 1,61 tokens por palabra en tamil. Tamaño del repositorio: 1,1 GB.

## Arquitectura y entrenamiento
Es un transformer decoder autorregresivo de arquitectura Llama con 12 capas, dimensión oculta 512, 8 cabezas de atención, activación SwiGLU con dimensión intermedia de 1.365, posiciones codificadas mediante RoPE y embeddings de entrada y salida atados. El tokenizador es un modelo Unigram de 48.036 tokens entrenado específicamente para tamil, diseñado para no partir las akshara en varios tokens.

El entrenamiento fue desde cero (no es un ajuste de un modelo preexistente) sobre 2,45 mil millones de tokens de texto tamil, predominantemente noticias y web, con procedencia de `ai4bharat/sangraha` y fuentes adicionales listadas en la model card con sus respectivas licencias. No se ha aplicado RLHF, DPO ni ajuste por instrucciones: el modelo mantiene únicamente el objetivo de modelado de lenguaje autoregresivo. Los documentos de entrenamiento se separaron con la etiqueta `[SEP]` (id 3), mientras que el padding usa id 0 (`[PAD]`). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto tamil en estilo noticias y web, con continuaciones coherentes a nivel de frase y párrafo.
- Razonamiento básico de superficie sobre la sintaxis tamil: concordancia de palabras y orden de implicaciones en pruebas de pares mínimos (98,03% de acierto sobre 3.000 pares).
- Reconocimiento/uso de la etiqueta `[SEP]` como separador de documento al inicio y al final de la generación.
- Capacidad limitada de inglés: el autor advierte que el inglés no es un punto fuerte.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión ni audio.
- No está ajustado a instrucciones: no responde a peticiones con formato instructivo ni mantiene conversaciones multi-turno.
- Control de repetición integrado en `generation_config.json` (temperature 0,7, top-p 0,9, top-k 40, `repetition_penalty` 1,15, `no_repeat_ngram_size` 4, max_new_tokens 256), lo que evita bucles degenerados con la configuración por defecto.

## Casos de uso
- Completado de textos periodísticos en tamil: el modelo está entrenado sobre noticias y web, por lo que puede autocompletar borradores, titulares o párrafos iniciales en el registro adecuado, siempre con un filtro de seguridad previo.
- Investigación sobre modelos de lenguaje de bajo recurso: la publicación de pesos en Apache-2.0, fuentes de entrenamiento y código de evaluación en `eval/` convierte al modelo en un caso de estudio reproducible para analizar cómo se comporta un modelo pequeño desde cero en una lengua morfológicamente rica.
- Adaptación a dominios concretos por fine-tuning: con 62 M parámetros, cabe en una sola GPU de consumo y puede reajustarse para clasificación de texto tamil, etiquetado o puntuación automática en sectores como agricultura, sanidad o administración regional.
- Evaluación de tokenizadores y métricas lingüísticas: la baja fertilidad (1,61 tokens/palabra) y el respeto a las akshara lo convierten en una referencia útil para comparar estrategias de tokenización sobre tamil y otras lenguas índicas.
- Filtrado y priorización de titulares o documentos de noticias: puede puntuar continuaciones o medir perplejidad en textos candidatos para decidir si un documento pertenece a un dominio, usando su log-verosimilitud por token.
- Generación de datos sintéticos controlados para experimentos de entrenamiento: al ser un modelo base, permite generar múltiples continuaciones con distintos muestreos (temperature, top-p, top-k) y producir conjuntos de textos tamil etiquetados fácilmente reutilizables.
- Despliegue local sin red ni GPU: con el GGUF q8_0 de 76 MB corre en CPU con llama.cpp, por lo que sirve para prototipos de generación tamil en entornos desconectados o con presupuesto muy reducido.
- Docencia y demostraciones sobre modelos de lenguaje: la pequeña huella y el código mínimo de carga en transformers (torch, transformers, sympy) permiten explicar y ejecutar un LLM completo en un portátil o en Google Colab sin coste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor informa únicamente de dos mediciones internas:

| Prueba | Resultado |
|---|---|
| Pares mínimos en tamil (3.000 pares) | 98,03% de acierto |
| Repetición con decodificación greedy (10 prompts, 200 tokens) | 88% de secuencias de 4 tokens repetidas sin control; 0% con control de repetición activado |

El propio autor indica explícitamente que aún no ha comparado el modelo frente a alternativas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 127 MB en f16, 76 MB en q8_0 GGUF. No cabe en GPU dedicadas actuales al ir por debajo de los mínimos de WWE; lo natural es ejecutarlo en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU de sistemas convencionales. En Colab, funciona en el entorno CPU sin GPU asignada.
- Cabida en GPU de consumo: sí, ocupa una fracción mínima incluso en tarjetas antiguas o iGPU (por ejemplo, JETSON o integradas con memoria compartida), pero no es su escenario objetivo.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp con GGUF, text-generation-inference y endpoints compatibles; no se documenta soporte de vLLM u Ollama.
- Latencia y throughput: no disponibles. El autor indica que la validación con GGUF se hizo en CPU con llama.cpp, sin cifras publicadas.
- Dependencias recomendadas: torch, transformers y sympy actualizados; el autor advierte un error de importación de `LlamaConfig` con versiones obsoletas de sympy.

## Comparativa con modelos similares
No hay datos de comparación publicados por el autor, por lo que la tabla siguiente refleja únicamente las características públicas del modelo frente a otras alternativas pequeñas para lenguas índicas.

| Aspecto | tamil-mathirai-small | Llama-3.2-1B (Meta) | Sarvam-2B / modelos tamil pequeños |
|---|---|---|---|
| Parámetros | 62 M | 1,2 mil millones | no disponible (2 B) |
| Contexto | 1.024 tokens | 128K tokens | no disponible |
| Idiomas | tamil, inglés (inglés limitado) | multilingüe (incluye tamil) | índicas y algunas más |
| Licencia | Apache-2.0 | Llama 3.2 Community License | no disponible |
| Ajuste instructivo | no | sí | sí |
| Ejecución en CPU | sí, con q8_0 76 MB | requiere ~1 GB en q4 | no disponible |

La principal diferencia observada es que tamil-mathirai-small está diseñado para completar texto y ser auditado/ajustado, mientras que las alternativas de mayor tamaño están orientadas a conversación y a una cobertura lingüística amplia. No se han documentado comparativas de benchmarks por parte del autor.

## Limitaciones y advertencias
- No dispone de ajuste de seguridad: el modelo no rechaza peticiones dañinas y puede producir contenido autolesivo, abusivo o sexual. Cualquier aplicación pública debe anteponer un filtro.
- Riesgo de alucinación alto en hechos: el ejemplo de la model card demuestra que el modelo inventa nombres, cifras y detalles (en el ejemplo, atribuye una declaración a un responsable meteorológico concreto inventado).
- Algoritmo sin ajuste instructivo ni plantilla de chat; no sirve para conversaciones multi-turno, asistentes ni flujos agente.
- Contexto de solo 1.024 tokens, insuficiente para documentos largos o diálogos extendidos.
- El inglés es un punto débil; tareas en inglés pueden ser incoherentes.
- Puede reproducir clichés y plantillas de la web (pies de página promocionales, avisos de sitio de noticias) que sobrevivieron a la limpieza del corpus.
- La decodificación greedy sin control de repetición degenera en bucles (88% de secuencias repetidas); hay que mantener los parámetros de repetición activados.
- Licencia Apache-2.0 a nivel de modelo, pero las licencias de los datos de entrenamiento deben revisarse en la sección correspondiente de la model card antes de usos comerciales derivados.
- No se han publicado benchmarks estándar ni comparativas con otros modelos.

## Enlaces
- Hugging Face: https://huggingface.co/NeuralNexim/tamil-mathirai-small
- Dataset de entrenamiento (referenciado en tags y model card): https://huggingface.co/datasets/ai4bharat/sangraha
- Paper asociado (tag de arXiv): https://arxiv.org/abs/2403.06350
- Directorio de evaluación citado en la model card: `eval/` dentro del repositorio del modelo.
- Repositorio de código o documentación adicional: no disponible en la información proporcionada.

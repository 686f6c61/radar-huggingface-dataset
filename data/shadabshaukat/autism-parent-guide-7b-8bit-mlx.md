# shadabshaukat/autism-parent-guide-7b-8bit-mlx

## Resumen

Autism Parent Guide 7B (MLX) es un ajuste fino del modelo Qwen/Qwen2.5-7B-Instruct orientado a generar orientación educativa en inglés sencillo para padres y cuidadores de niños con trastorno del espectro autista (TEA). Lo desarrolla el usuario de Hugging Face shadabshaukat y se distribuye en formato MLX, optimizado para Apple Silicon, con cuantización de 8 bits.

El modelo parte de la variante de 4 bits de Qwen2.5-7B-Instruct y aplica un ajuste supervisado con LoRA fusionado, entrenado sobre un corpus de 143 artículos de acceso abierto de PubMed Central con licencias permisivas (CC BY, CC0 o dominio público) y destilación de conocimiento en caja negra desde un modelo profesor denominado Qwen4-35B-A3B ejecutado localmente. El objetivo es traducir literatura clínica revisada por pares a explicaciones prácticas y empáticas, no sustituir la valoración clínica.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo completo de curaduría de datos con higiene de licencias, destilación offline y despliegue local en un MacBook Pro M4 Pro con 48 GB de memoria unificada. El repositorio tiene 8,1 GB y, en el momento de la consulta, registraba 0 descargas y 0 likes. No es un modelo clínico ni de diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-7B-Instruct, familia Qwen2), ajuste con LoRA fusionado en MLX |
| Parametros totales | 7B (tamaño nominal derivado del modelo base Qwen2.5-7B-Instruct; no se publica recuento verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (recomendada para fidelidad del LoRA fusionado) y 4 bits soportada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso derivado de Qwen2.5-7B-Instruct, tomado a través de mlx-community/Qwen2.5-7B-Instruct-4bit y ajustado mediante LoRA SFT fusionado para ejecutarse en MLX. El entrenamiento se realizó en un MacBook Pro M4 Pro con 48 GB de memoria unificada.

El pipeline de datos tuvo dos fases documentadas. Primero, curaduría de un corpus piloto de 143 artículos de texto completo de PubMed Central Open Access, obtenidos con NCBI E-utilities (ESearch + EFetch con History Server), filtrados estrictamente por licencia permisiva (CC BY, CC0 o dominio público); se excluyeron los artículos con licencias NC, ND o desconocidas, y se limpiaron bibliografías, citas en línea, figuras, tablas, afiliaciones, financiación y editoriales de menos de 300 palabras, quedando unas 934.280 palabras limpias. Segundo, destilación en caja negra offline: los artículos se trocearon en bloques alineados por párrafo de unas 1.000 palabras y un profesor local denominado Qwen4-35B-A3B, servido con oMLX, generó pares pregunta-respuesta en inglés sencillo y fundamentados en cada bloque. El conjunto SFT piloto resultante contiene 388 pares de chat (369 de entrenamiento y 19 de validación) en JSONL con formato de mensajes de MLX. No se documenta uso de RLHF ni de DPO en la informacion disponible.

## Capacidades

- Generación de texto conversacional en inglés con un tono empático y de lenguaje claro orientado a padres y cuidadores.
- Explicación en lenguaje sencillo de conceptos de investigación sobre autismo, como regulación sensorial, horarios visuales, apoyos a la comunicación o rutinas de comida.
- Resumen y adaptación de literatura revisada por pares a formato de preguntas y respuestas.
- Uso recomendado como generador local dentro de un pipeline de RAG sobre artículos verificados de autismo para respuestas respaldadas por citas.
- Soporte de rol de sistema, plantilla de chat y generación con control de temperatura (la model card sugiere temperatura 0,3 y 400 tokens máximos).
- Capacidades multilingües: limitadas al inglés; no se declara soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Atención y orientación a familias en primera línea: un servicio web local o intranet puede usar el modelo para responder dudas frecuentes de padres sobre rutinas de sueño, berrinches o selectividad alimentaria, siempre con un descargo médico visible y derivando a profesionales.
- Asistente en consulta de pediatría o logopedia: el profesional puede generar borradores de explicaciones para entregar a los padres tras una consulta, con el modelo actuando sobre material propio y revisión humana obligatoria.
- Generador dentro de un RAG documental: indexando artículos de PMC o guías locales verificadas, el modelo produce respuestas parafraseadas que citan la fuente recuperada, aprovechando su entrenamiento específico en estilos de respuesta fundamentados.
- Apoyo a asociaciones y talleres para familias: generación de fichas prácticas, guiones para conversaciones difíciles o listas de estrategias de regulación sensorial para repartir en talleres presenciales.
- Procesamiento local sin nube por privacidad: al ejecutarse en Apple Silicon con mlx-lm, permite a clínicas pequeñas y asociaciones trabajar con consultas sensibles sobre menores sin enviar datos a servicios externos.
- Herramienta de demostración para investigación sobre RAG en salud: sirve como caso de estudio de curaduría con higiene de licencias y destilación en caja negra desde un modelo profesor local.
- Traducción estilística de extractos académicos: dado un fragmento de artículo que el usuario introduzca, el modelo puede reformularlo en inglés divulgativo para materiales de asociaciones, con revisión por un profesional sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Despliegue previsto: Apple Silicon (M1, M2, M3 o M4) con la librería mlx-lm instalada; el modelo se entrenó en un MacBook Pro M4 Pro con 48 GB de memoria unificada.
- El repositorio ocupa 8,1 GB; el contexto de memoria de inferencia debe añadir la caché KV, cuyo tamaño depende de la longitud de contexto configurada, dato no disponible.
- La model card recomienda la cuantización de 8 bits para preservar la fidelidad del LoRA fusionado, con 4 bits como opción soportada; la variante base utilizada era de 4 bits.
- No se documentan estimaciones de VRAM para GPU CUDA, ni despliegue con vLLM, TGI, llama.cpp u Ollama, ya que el formato MLX no es directamente compatible con esos motores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Adecuación a GPU de consumo: no aplica directamente, pues requiere el backend MLX de Apple; no se certifica su ejecución en RTX 4090, A100, H100 ni GPUs convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Autism Parent Guide 7B (MLX) | 7B (nominal) | No disponible | Autismo, orientacion a padres, ingles | Apache 2.0 | MLX safetensors |
| Qwen2.5-7B-Instruct | 7B | No disponible en la informacion proporcionada | Instrucciones generales, multilingue | Apache 2.0 | safetensors, MLX, GGUF (variantes de la comunidad) |
| Modelos medicos ajustados de 7B de la comunidad | No disponible | No disponible | Salud general | Variable segun autor | Variable |

La comparación directa con alternativas especializadas en autismo no está disponible en la informacion proporcionada. Frente a su modelo base, la principal diferencia es el dominio de entrenamiento, el tono divulgativo en inglés y el despliegue en MLX con cuantización de 8 bits; el contexto y las capacidades declaradas se limitan a lo documentado por el autor.

## Limitaciones y advertencias

- El propio autor declara que el modelo es solo para apoyo educativo e informativo: no diagnostica autismo ni ninguna condición médica y no debe usarse para elegir dosis de medicación o suplementos.
- Riesgo de alucinación: el ajuste fino se realizó con 388 pares de chat sintéticos generados por un profesor local, de modo que el modelo puede producir afirmaciones plausibles pero no fundamentadas en la literatura.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; el entrenamiento se limita a literatura de PMC en inglés con licencias permisivas, lo que puede infrarepresentar contextos culturales y lingüísticos no anglófonos.
- Idioma: solo inglés; no se ha validado su uso en castellano ni en otros idiomas.
- Entrenamiento muy ligero en volumen (369 ejemplos de entrenamiento y 19 de validación); la generalización fuera del estilo de preguntas del corpus piloto es incierta.
- No está validado para intervención en crisis, autolesión ni emergencias conductuales agudas.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del modelo base y el autor restringe el ámbito a asesoramiento educativo; cualquier despliegue sanitario debería someterse a revisión clínica y regulatoria.
- Uso en producción: sin benchmarks ni evaluación externa, no debería integrarse en sistemas de decisión clínica sin validación adicional; el repositorio no registra descargas ni likes, por lo que carece de contraste de la comunidad.
- El formato MLX limita el despliegue fuera de Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shadabshaukat/autism-parent-guide-7b-8bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante MLX de 4 bits citada: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- NCBI E-utilities (fuente del corpus): https://www.ncbi.nlm.nih.gov/books/NBK25501/
- PubMed Central Open Access: https://www.ncbi.nlm.nih.gov/pmc/

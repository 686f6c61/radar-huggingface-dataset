# ReadyArt/Dark-Craving-26B-A4B

## Resumen

Dark-Craving-26B-A4B es un ajuste fino (fine-tune) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario ReadyArt y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto orientado a contenido para adultos, roleplay explícito y conversación sin alineamiento (unaligned), según indican sus propias etiquetas (nsfw, explicit, ERP, adult-content, mature, unaligned). El repositorio está marcado como no apto para todas las audiencias y su acceso es restringido (gated), por lo que requiere aceptar condiciones en la plataforma antes de descargarlo.

El modelo hereda la arquitectura y el tamaño del modelo base: 25.805.936.206 parámetros totales declarados en los pesos safetensors (aproximadamente 25,8 mil millones), lo que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4 mil millones de parámetros activos, a juzgar por el sufijo "A4B" del nombre. El repositorio ocupa 51,6 GB en formato safetensors.

La relevancia de esta ficha es acotada: se publica como un fine-tune de nicho para conversación adulta y roleplay, con muy poca información técnica publicada (cero descargas en el momento de la consulta y dos likes). No se dispone de model card detallada, datos de entrenamiento, benchmarks ni documentación sobre el proceso de ajuste, por lo que buena parte de los apartados técnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de google/gemma-4-26B-A4B-it; detalles no disponibles) |
| Parametros totales | 25.805.936.206 (según safetensors) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo más allá de su condición de fine-tune de google/gemma-4-26B-A4B-it. El nombre y el recuento de parámetros apuntan a una arquitectura de mezcla de expertos (MoE) con aproximadamente 26 mil millones de parámetros totales y alrededor de 4 mil millones activos por token, pero no hay model card que confirme la configuración de expertos, el mecanismo de atención ni la longitud de contexto nativa.

Tampoco se documentan los datos de entrenamiento del ajuste: no se indica el número de tokens utilizados, la composición del dataset (presumiblemente conversaciones y roleplay para adultos), ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. Las etiquetas del repositorio (unaligned, explicit, ERP) sugieren que el fine-tune busca eliminar o relajar las salvaguardas del modelo base, pero no hay información verificable sobre el método empleado. Cualquier afirmación sobre innovaciones técnicas (decodificación especulativa, atención lineal, etc.) sería especulativa y no se incluye.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno.
- Roleplay y conversación de carácter explícito para adultos (ERP), según las etiquetas del repositorio.
- Comportamiento "unaligned": presumiblemente menor rechazo a peticiones que el modelo base rechazaría, aunque no hay documentación que lo cuantifique.
- Instrucciones conversacionales heredadas del modelo base instruct (gemma-4-26B-A4B-it).
- Soporte de tool calling / function calling: no disponible (no documentado en este fine-tune).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Roleplay conversacional para adultos: el modelo está ajustado específicamente para mantener personajes y narrativa explícita en conversaciones multi-turno, lo que lo hace adecuado para plataformas de ficción interactiva con audiencia adulta verificada.
- Generación de ficción erótica: puede emplearse como asistente de escritura para autores que necesiten generar borradores de narrativa explícita, con control de tono y personajes a través del prompt de sistema.
- Simulación de personajes en videojuegos para adultos: integrado en motores de diálogo, permite respuestas coherentes y explícitas sin las restricciones del modelo base, siempre que la plataforma aplique verificación de edad.
- Chatbot de acompañamiento con contenido maduro: para productos de nicho que requieran conversación afectiva o explícita y que asuman las obligaciones legales correspondientes.
- Investigación sobre alineamiento y seguridad: sirve como caso de estudio de un modelo "unaligned" para analizar qué tipos de contenido genera un fine-tune sin salvaguardas y comparar su comportamiento con el base.
- Generación de datos sintéticos para entrenamiento de filtros de contenido: las salidas del modelo pueden usarse como corpus negativo para entrenar clasificadores de moderación, dado su sesgo hacia contenido explícito.
- Prototipado de experiencias conversacionales de nicho: para equipos que necesiten evaluar la viabilidad de un producto de roleplay adulto antes de invertir en un ajuste propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 52 GB solo para pesos, más overhead de activaciones y caché KV; se requieren GPUs con 80 GB (A100, H100) o configuraciones multi-GPU.
- Cuantización a 8 bits: aproximadamente 26 GB de pesos, viable en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas o con offloading parcial.
- Cuantización a 4 bits: en torno a 13-15 GB de pesos, lo que permitiría ejecución en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080, siempre que existan pesos GGUF/AWQ/GPTQ publicados (no documentados en el repositorio).
- Al ser un modelo MoE con ~4B activos, el throughput por token puede ser favorable respecto a un denso de 26B, pero no hay mediciones publicadas.
- Opciones de despliegue: vLLM o TGI para safetensors en servidor; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, que no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ReadyArt/Dark-Craving-26B-A4B | 25,8B totales (~4B activos, sin confirmar) | no disponible | apache-2.0 | Roleplay adulto, unaligned | Gated en HF |
| google/gemma-4-26B-A4B-it | ~26B totales (~4B activos) | no disponible | Gemma license | Instruct generalista | Público en HF |
| Alternativas de roleplay NSFW de tamaño similar | no disponible | no disponible | variable | Roleplay adulto | variable |

No se dispone de información suficiente para comparar rendimiento con otros fine-tunes de roleplay de la misma categoría; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido explícito para adultos: el modelo está diseñado para generar material NSFW y no debe exponerse a menores; requiere verificación de edad en cualquier despliegue.
- Modelo "unaligned": es previsible que genere contenido que el modelo base rechazaría, incluyendo material sensible; no se han publicado evaluaciones de seguridad.
- Riesgo de alucinación: no documentado, pero inherente a los modelos generativos de este tamaño; sin benchmarks no puede cuantificarse.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (Gemma) tiene sus propias condiciones de uso que deben respetarse; conviene revisar la compatibilidad de la licencia derivada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas en pipelines.
- Sin model card técnica: no hay información sobre datos de entrenamiento, sesgos, método de ajuste ni evaluación, lo que dificulta su uso responsable en producción.
- Sesgos conocidos: no documentados; los fine-tunes de roleplay suelen amplificar estereotipos de género y contenido explícito no solicitado.
- Madurez del repositorio: cero descargas y publicación reciente (noviembre de 2026), sin comunidad ni soporte; no recomendable como dependencia crítica sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/ReadyArt/Dark-Craving-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

# pbezerra/UIGEN-FX-4B-RL-Preview-NVFP4

## Resumen
UIGEN-FX-4B-RL-Preview-NVFP4 es una cuantización en NVFP4 (8 bits, formato ModelOpt) del modelo UIGEN-FX-4B-Preview, desarrollado por Tesslate y redistribuido por el usuario pbezerra. UIGEN-FX-4B es un modelo de generación de texto especializado en generación de interfaces web: HTML, CSS y Tailwind CSS. «FX» significa «Frontend Engineer», y el modelo está orientado a producir marcado web listo para producción a partir de una única instrucción, con sesgo hacia diseño mobile-first y JavaScript mínimo por defecto.

La variante -RL-Preview se entrena con señales relacionadas con accesibilidad, Axe y Lighthouse para mejorar SEO, accesibilidad y reproducibilidad del código generado. La versión cuantizada NVFP4 reduce el peso del repositorio a 2.8 GB, lo que facilita su despliegue en hardware de consumo.

Esta ficha documenta la versión NVFP4 publicada el 1 de enero de 2027. El modelo base pertenece a la familia Qwen3 según las etiquetas del repositorio, tiene 4.000 millones de parámetros nominales (según el nombre del modelo) y está etiquetado únicamente para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del repositorio) |
| Parámetros totales | 4B (según la denominación del modelo; no verificado en la model card) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (8-bit, ModelOpt); pesos publicados en formato cuantizado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo base es UIGEN-FX-4B-Preview de Tesslate, etiquetado como qwen3 y perteneciente a la serie UIGEN orientada a generación de interfaces web. Se trata de un modelo de 4B parámetros ajustado para generar HTML, CSS y clases de Tailwind CSS. El entrenamiento incluyó optimización guiada por métricas de accesibilidad (A11y, Axe) y de rendimiento web (Lighthouse), con el objetivo de producir páginas más accesibles, mejor puntuadas en SEO y reproducibles. El dataset declarado es Tesslate/UIGEN-T2.

Esta variante ha sido cuantizada por pbezerra usando ModelOpt en formato NVFP4 (8 bits), conservando la funcionalidad del modelo base con una huella de memoria notablemente reducida (2.8 GB en el repositorio). La model card advierte de que es una vista previa de investigación y recomienda usar `repeat_penalty` o `frequency_penalty` iguales o superiores a 1.1 para evitar repeticiones. No se especifican datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Generación de texto orientada a código web: HTML, CSS y Tailwind CSS.
- Generación de interfaces de usuario completas a partir de una única instrucción.
- Sesgo hacia salida mobile-first y JavaScript mínimo por defecto.
- Énfasis en accesibilidad (A11y), puntuaciones Axe y Lighthouse, y SEO.
- Conversación multi-turno (etiqueta `conversational`).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- **Prototipado rápido de landing pages**: el modelo genera marcado HTML y CSS con Tailwind a partir de un prompt descriptivo, permitiendo iterar sobre el diseño sin escribir el marcado desde cero.
- **Generación de componentes accesibles**: gracias al entrenamiento guiado por A11y y Axe, el modelo tiende a producir marcado con atributos ARIA y estructura semántica, útil para equipos que necesitan componentes conformes a estándares de accesibilidad.
- **Creación de plantillas SEO-friendly**: el entrenamiento con puntuaciones Lighthouse y SEO favorece la generación de páginas con etiquetas meta y estructura optimizada, reduciendo el trabajo manual de revisión.
- **Generación de interfaces mobile-first**: el sesgo del modelo hacia diseño responsive y JavaScript mínimo reduce el trabajo de refactorización para dispositivos móviles.
- **Asistentes conversacionales en herramientas de diseño**: la naturaleza conversacional del modelo permite mantener diálogos de varias vueltas para refinar una maqueta generada.
- **Generación de documentos HTML para email o newsletters**: al producir CSS embebido o Tailwind, puede servir como generador de plantillas de mailing con estructura accesible.
- **Integración en pipelines de generación de sitios estáticos**: al cuantizarse a NVFP4 y caber en memoria reducida, puede desplegarse como servicio de generación en un pipeline de CI que construya sitios estáticos a partir de descripciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El model-index de la model card declara la entrada UIGEN-FX-4B-Preview con una lista `results` vacía.

## Requisitos de hardware
- **VRAM estimada para inferencia**: el repositorio ocupa 2.8 GB, por lo que la inferencia en NVFP4 requiere aproximadamente 3-4 GB de VRAM sumando activaciones y el KV cache.
- **GPU recomendadas**: cualquier GPU con soporte para cuantización NVFP4 (familia Blackwell en adelante). Para GPUs Ampere o anteriores, la cuantización NVFP4 puede no ser compatible y habría que usar el modelo base sin cuantizar.
- **GPU de consumo**: cabe holgadamente en GPUs de consumo con 8 GB o más de VRAM siempre que soporten NVFP4; en GPUs más antiguas se recomienda el modelo base en formato estándar.
- **Opciones de despliegue**: transformers (la librería declarada), text-generation-inference y endpoints compatibles según las etiquetas del repositorio. Ollama y llama.cpp no están declarados y la compatibilidad NVFP4 con esos motores no está confirmada.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Idioma |
|---|---|---|---|---|---|
| UIGEN-FX-4B-RL-Preview-NVFP4 | 4B (nominal) | No disponible | Apache 2.0 | NVFP4 (8-bit) | Inglés |
| UIGEN-FX-4B-Preview (base) | 4B (nominal) | No disponible | Apache 2.0 | Original (no indicada) | Inglés |
| Otros modelos especializados en generación web de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos alternativos de la misma categoría no está disponible en la información proporcionada. El modelo base sin cuantizar es la única alternativa directamente comparable documentada.

## Limitaciones y advertencias
- Es una vista previa de investigación: la propia model card advierte de que algunas generaciones pueden no estar listas para producción.
- La model card recomienda usar `repeat_penalty` o `frequency_penalty` >= 1.1 para mitigar repeticiones.
- Solo se declara soporte para inglés; no se garantiza calidad en otros idiomas.
- La cuantización NVFP4 puede introducir pérdida de precisión frente al modelo base; no se proporcionan evaluaciones cuantitativas de la degradación.
- Los artefactos generados pueden requerir revisión manual: riesgo de alucinación en contenido textual y de código HTML/CSS incorrecto.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso de licencia.
- El recuento de parámetros no está verificado en la model card; el tamaño de 4B proviene de la denominación del modelo.
- La compatibilidad de la cuantización NVFP4 con motores distintos de transformers y TGI no está declarada.

## Enlaces
- [Repositorio Hugging Face de pbezerra/UIGEN-FX-4B-RL-Preview-NVFP4](https://huggingface.co/pbezerra/UIGEN-FX-4B-RL-Preview-NVFP4)
- [Modelo base Tesslate/UIGEN-FX-4B-Preview](https://huggingface.co/Tesslate/UIGEN-FX-4B-Preview)
- Dataset declarado: Tesslate/UIGEN-T2 (referencia disponible en los metadatos del repositorio de Hugging Face).

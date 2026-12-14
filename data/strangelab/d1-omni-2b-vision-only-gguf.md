# strangelab/d1-Omni-2B-vision-only-GGUF

## Resumen

`strangelab/d1-Omni-2B-vision-only-GGUF` es una cuantización GGUF de un proyector visual (mmproj) derivado de `LiquidAI/d1-Omni-2B`, orientada exclusivamente a decisiones visuales binarias del tipo "presencia de persona" mediante un umbral de probabilidad de 0,5. El autor, strangelab, lo publica como un artefacto complementario para ejecutar inferencia local en llama.cpp (build b13171) en hardware de borde, con un tamaño de proyector de unos 203 MB.

El modelo no es un modelo de lenguaje completo: es el componente de proyección de imagen que acompaña al modelo base d1-Omni-2B de LiquidAI y que debe emparejarse con un modelo GGUF compatible (por ejemplo, Paretrix Femto de Soulfate24 o el Q8_0 original de LiquidAI). Con esa pareja se obtienen decisiones visuales de sistema uno (rápidas, de un solo paso) con un total de pesos de 977,1 MB en la configuración mínima documentada.

Su relevancia radica en la eficiencia: permite clasificación de imagen en local con llama.cpp, sin depender de APIs, y con una huella de memoria reducida frente al par original Q8_0 (2.172 MB). La licencia heredada es lfm1.0 (Liquid Foundation Model License), por lo que las condiciones de uso comercial deben revisarse en el enlace de licencia del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) para el modelo base d1-Omni-2B; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el proyector se publica en Q8_0 (203 MB) y se documentan combinaciones con modelos Q8, Q4 (AtomicChat) y Femto |
| Idiomas soportados | No disponible (el pipeline es image-classification) |
| Licencia | lfm1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (mmproj) para llama.cpp |

## Arquitectura y entrenamiento

El artefacto es un proyector visual en formato GGUF (mmproj) pensado para llama.cpp, que transforma las características de la imagen en representaciones consumibles por el modelo base `LiquidAI/d1-Omni-2B`. La información disponible no detalla la arquitectura interna del proyector (tipo de vision encoder, número de capas, dimensión de proyección) ni los datos de entrenamiento del modelo base. El autor lo enmarca en el concepto "s1ght" de decisiones visuales de sistema uno, es decir, inferencia directa de una decisión binaria a partir de la imagen.

El proyector está optimizado para un uso concreto: clasificar presencia de persona con un umbral de 0,5. Según la model card, funciona tanto con el modelo Q8_0 original de LiquidAI como con variantes comunitarias como Paretrix Femto; sin embargo, si se necesita audio, debe usarse el proyector original. El modelo de 600M de la misma familia requiere un proyector distinto, por lo que no es intercambiable.

## Capacidades

- Clasificación de imagen binaria: presencia de persona con umbral de probabilidad 0,5.
- Decisiones visuales de "sistema uno": inferencia directa en un solo paso, sin cadena de razonamiento.
- Ejecución local en llama.cpp (build b13171 documentado) con soporte de mmproj.
- Compatibilidad con múltiples modelos GGUF del ecosistema d1-Omni-2B (Q8_0 original de LiquidAI, Paretrix Femto, variantes Q4).
- Orientado a hardware de borde por su reducida huella de pesos (203 MB el proyector; 977,1 MB el par mínimo documentado).
- No soporta audio: para audio es obligatorio el proyector original de LiquidAI.
- Generación de texto, tool calling, agentes y capacidades multilingües: no disponibles en este artefacto, que es exclusivamente un proyector visual para clasificación.

## Casos de uso

- Detección de presencia en cámaras de vigilancia doméstica: el modelo clasifica si hay una persona en la imagen con umbral 0,5, ejecutándose en local con llama.cpp sobre un dispositivo de borde y sin enviar imágenes a la nube.
- Control de acceso y ocupación en espacios: integrado en un pipeline que captura fotogramas y consulta la probabilidad de persona, permite activar o desactivar sistemas de iluminación, climatización o alarmas según ocupación.
- Filtrado previo en pipelines de visión: como etapa de descarte rápido (sistema uno) antes de invocar modelos de detección más costosos, reduciendo el cómputo en fotogramas sin personas.
- Aplicaciones de privacidad por diseño: al ejecutarse en local con pesos de menos de 1 GB en la configuración mínima, encaja en escenarios donde las imágenes no pueden salir del dispositivo (sanidad, hogar, industria).
- Prototipado rápido de clasificadores visuales: al ser un GGUF compatible con llama.cpp y con parejas de modelos documentadas, permite validar umbrales y tasas de error en un portátil antes de invertir en infraestructura.
- Automatización de conteo o presencia en comercio minorista: combinado con un capturador de imágenes, permite estimar presencia de clientes por zona con un coste de hardware muy bajo.
- Evaluación comparativa de cuantizaciones: el autor publica métricas para distintas parejas (Q8, Q4, Femto), lo que facilita elegir el compromiso tamaño/precisión adecuado para cada despliegue.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre clasificación de presencia de persona con umbral 0,5 en llama.cpp b13171 sobre Apple M4:

| Configuracion | Bytes totales | Correctos | Falsos positivos | Falsos negativos |
|---|---|---|---|---|
| 600M Q8 + proyector 600M image-only (COCO128, 128 imagenes) | 510.022.784 | 119/128 | 6 | 3 |
| 600M AtomicChat Q4 + proyector 600M image-only (COCO128) | 358.387.040 | 118/128 | 7 | 3 |
| 2B Q8 + Liquid Q8 (COCO128) | 2.172.345.280 | 127/128 | 0 | 1 |
| 2B Q8 + proyector 2B image-only (COCO128) | 2.049.272.704 | 127/128 | 0 | 1 |
| 2B Q8 sin cambios, probabilidades de persona (COCO128) | No disponible | 128/128 | No disponible | No disponible |
| 2B Femto + Paretrix Balanced (COCO128) | 1.142.185.664 | 127/128 | 0 | 1 |
| 2B Femto + Liquid Q8 (COCO128) | 1.100.209.568 | 127/128 | 0 | 1 |
| 2B Femto + proyector 2B image-only (COCO128) | 977.136.992 | 127/128 | 0 | 1 |

| Configuracion | Correctos | Falsos positivos | Falsos negativos |
|---|---|---|---|
| 600M Q8 + proyector 600M image-only (COCO val, 64 imagenes balanceadas) | 60/64 | 4 | 0 |
| 600M AtomicChat Q4 + proyector 600M image-only (COCO val, 64) | 60/64 | 4 | 0 |
| 2B Q8 + Liquid Q8 (COCO val, 64) | 63/64 | 1 | 0 |
| 2B Q8 + proyector 2B image-only (COCO val, 64) | 63/64 | 1 | 0 |
| 2B Q8 sin cambios, probabilidades de persona (COCO val, 64) | 64/64 | No disponible | No disponible |
| 2B Femto + proyector 2B image-only (COCO val, 64) | 63/64 | 1 | 0 |

## Requisitos de hardware

- Huella de pesos del proyector: 203 MB (Q8_0). El par mínimo documentado con Paretrix Femto suma 977,1 MB; el par original Q8_0 de LiquidAI suma 2.172 MB.
- La cifra de descarga no incluye llama.cpp ni la memoria de trabajo en ejecución, que será mayor que el tamaño de los pesos.
- GPU recomendadas: no disponibles en la información proporcionada; el autor reporta mediciones en Apple M4 con llama.cpp b13171.
- Cabe en GPU de consumo y en dispositivos de borde por el reducido tamaño de pesos, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (build b13171 documentado) mediante mmproj; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan exactitudes y bytes totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (COCO128, umbral 0,5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-Omni-2B vision-only GGUF (este) | No disponible (proyector de 203 MB) | No disponible | 127/128 con Femto (977,1 MB) o Q8 (2.049 MB) | lfm1.0 | Hugging Face |
| d1-Omni-2B GGUF original de LiquidAI | 2B (familia) | No disponible | 127/128 con Q8 (2.172 MB) | lfm1.0 | Hugging Face |
| d1-omni-600M vision-only GGUF | 600M (familia) | No disponible | 119/128 con Q8 (510 MB); 118/128 con Q4 (358 MB) | No disponible | Hugging Face |

La comparativa se limita a variantes de la misma familia d1-Omni; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es solo un proyector visual: no funciona por sí solo y requiere emparejarse con un modelo GGUF compatible del ecosistema d1-Omni-2B.
- No soporta audio; para audio debe usarse el proyector original de LiquidAI.
- El proyector del modelo de 600M no es compatible con este; mezclarlos produce resultados inválidos.
- Las métricas publicadas son declaradas por el autor y están marcadas como no verificadas; deben tomarse como orientativas.
- La evaluación se limita a una tarea binaria (presencia de persona, umbral 0,5) sobre COCO128 y una muestra de 64 imágenes de COCO val; no hay evidencia de generalización a otras clases, dominios o umbrales.
- Licencia lfm1.0: revisar las condiciones de uso comercial antes de desplegar en producción.
- No se detallan sesgos, idiomas ni comportamiento fuera de la tarea de clasificación binaria.
- El tamaño de descarga no refleja la memoria de trabajo real en inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/d1-Omni-2B-vision-only-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- GGUF original de LiquidAI: https://huggingface.co/LiquidAI/d1-Omni-2B-GGUF/tree/36707287af55fc9ab03e34bda6a6cc82075499b1
- Paretrix Femto (Soulfate24): https://huggingface.co/Soulfate24/d1-Omni-2B-Paretrix-GGUF/tree/7c890509699bd79c53e3c8fc9dda8e7084f19cfe
- Variante 600M vision-only: https://huggingface.co/strangelab/d1-omni-600M-vision-only-GGUF
- llama.cpp build b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171

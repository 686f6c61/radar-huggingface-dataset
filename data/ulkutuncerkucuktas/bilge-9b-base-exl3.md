# UlkuTuncerKucuktas/Bilge-9B-base-exl3

## Resumen

Bilge-9B-base-exl3 es una cuantización no oficial del modelo Bilge-9B-Base desarrollado por TÜBİTAK BİLGEM, publicada por el usuario UlkuTuncerKucuktas. Se trata de una conversión al formato EXL3 (exllamav3), una técnica de cuantización orientada a la inferencia eficiente en GPU que permite reducir el peso del modelo manteniendo buena parte de su calidad. El modelo original es un transformer de 9.000 millones de parámetros entrenado principalmente para turco e inglés.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar un modelo de 9B en GPU de consumo: la rama de 4.0 bits por peso ocupa 5,55 GB en disco y requiere unos 6,62 GB de VRAM, frente a los 19,15 GB del modelo original en transformers. Además, el rendimiento en generación se multiplica (de 26 a unos 185-204 tokens/s en una H200), lo que lo hace atractivo para prototipado rápido y despliegues con recursos limitados.

El repositorio incluye cinco ramas (original y cuantizaciones a 6.0, 5.0, 4.0 y 3.0 bpw), cada una con métricas de calidad en benchmarks en turco y datos de memoria y velocidad medidos en una GPU H200. La licencia es la Bilge Community License 1.0, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Bilge-9B-Base); cuantizacion EXL3 (exllamav3) |
| Parametros totales | 9B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6.0, 5.0, 4.0 y 3.0 bits por peso (bpw) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Bilge Community License 1.0) |
| Formato de pesos | EXL3 (exllamav3); no safetensors ni GGUF |
| Tamano del repo | 24,2 GB (todas las ramas) |
| Tamano por rama | 18,06 GB (original), 7,52 GB (6.0bpw), 6,54 GB (5.0bpw), 5,55 GB (4.0bpw), 4,57 GB (3.0bpw) |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Cuantizado por | UlkuTuncerKucuktas (no oficial) |

## Arquitectura y entrenamiento

El modelo subyacente, Bilge-9B-Base, es un transformer de 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM, con foco en turco e inglés. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas particulares del modelo base.

La contribución de este repositorio es exclusivamente la cuantización: se aplica EXL3 (el formato de exllamav3) sobre los pesos originales para producir versiones de 6.0, 5.0, 4.0 y 3.0 bits por peso. El autor reporta que las versiones cuantizadas mantienen la calidad en benchmarks en turco con degradación moderada a 3.0 bpw, y que el uso de exllamav3 en lugar de transformers multiplica el throughput de generación por un factor de aproximadamente 7 a 8. No se documentan cambios en el tokenizador ni en la configuración de contexto.

## Capacidades

- Generación de texto en turco e inglés.
- Razonamiento y respuesta a preguntas evaluados en ARC-Challenge-TR.
- Resolución de problemas matemáticos evaluados en GSM8K-TR.
- Razonamiento de sentido común evaluado en HellaSwag-TR y PIQA-TR.
- Inferencia eficiente en GPU mediante el runtime exllamav3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Despliegue de un modelo de 9B en GPU de consumo: la rama de 4.0 bpw requiere unos 6,62 GB de VRAM, por lo que cabe en tarjetas como RTX 3060 de 12 GB o RTX 4070, permitiendo ejecutar un modelo de 9B en local sin infraestructura de datacenter.
- Prototipado rápido de aplicaciones en turco: con 16799 tokens/s de prompt y 185 tokens/s de generación en H200 a 4.0 bpw, el ciclo de iteración es muy corto para pruebas de prompting y evaluación de respuestas.
- Generación de texto a gran escala en turco: el alto throughput de las ramas cuantizadas permite procesar lotes grandes de documentos o resúmenes con coste de cómputo reducido.
- Evaluación comparativa de cuantizaciones: las cinco ramas con métricas publicadas permiten estudiar el compromiso entre tamaño, velocidad y calidad (por ejemplo, comparar 6.0 bpw frente a 3.0 bpw en GSM8K-TR).
- Investigación en eficiencia de inferencia: sirve como caso de estudio de EXL3 frente a transformers, con datos de memoria y velocidad medidos en la misma GPU.
- Asistente de texto en entornos con presupuesto de VRAM ajustado: la rama de 3.0 bpw (5,69 GB de VRAM) permite integrar generación de texto en servidores modestos o en estaciones de trabajo con una sola GPU.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en una GPU H200 con 512 tokens de lectura y 128 de escritura. Las preguntas de ARC se formulan con 25 ejemplos resueltos, GSM8K con 5, HellaSwag con 10 y PIQA sin ejemplos.

| Rama | Tamano (GB) | ARC-Challenge-TR | GSM8K-TR | HellaSwag-TR | PIQA-TR | VRAM (GB) | Prompt tok/s | Generacion tok/s |
|---|---|---|---|---|---|---|---|---|
| original (transformers) | 18,06 | 52,47 | 61,41 | 68,15 | 73,18 | 19,15 | 11098 | 26 |
| 6.0 bpw | 7,52 | 53,41 | 60,35 | 68,53 | 73,12 | 8,67 | 14262 | 170 |
| 5.0 bpw | 6,54 | 52,22 | 58,83 | 68,60 | 72,96 | 7,69 | 16503 | 190 |
| 4.0 bpw | 5,55 | 52,05 | 59,59 | 68,08 | 72,85 | 6,62 | 16799 | 185 |
| 3.0 bpw | 4,57 | 52,13 | 57,16 | 66,92 | 72,36 | 5,69 | 16635 | 204 |

## Requisitos de hardware

- VRAM estimada para inferencia (según el autor, en H200): 19,15 GB (original), 8,67 GB (6.0 bpw), 7,69 GB (5.0 bpw), 6,62 GB (4.0 bpw) y 5,69 GB (3.0 bpw).
- GPU recomendadas: H200 para las mediciones reportadas; en la práctica, cualquier GPU con VRAM suficiente para la rama elegida.
- Cabe en GPU de consumo: sí, las ramas de 4.0 y 3.0 bpw caben en tarjetas de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070); la rama de 5.0 bpw requiere al menos 8 GB y la de 6.0 bpw alrededor de 9-10 GB.
- Opciones de despliegue: exclusivamente exllamav3 (el formato EXL3 no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa). El modelo original puede ejecutarse con transformers.
- Latencia y throughput: medidos en H200 con 512 tokens de prompt y 128 generados; la generación pasa de 26 tok/s (transformers) a 170-204 tok/s en las ramas EXL3.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente compara las distintas ramas del propio modelo (original frente a 6.0, 5.0, 4.0 y 3.0 bpw), sin referencias a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Cuantización no oficial: el autor indica explícitamente que no es un lanzamiento oficial de Bilge; la calidad y el soporte dependen de un tercero.
- Licencia Bilge Community 1.0: es una licencia "other" que debe revisarse antes de cualquier uso comercial; no se detallan aquí sus términos.
- Idiomas limitados a turco e inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se puede asumir una ventana amplia para conversaciones multi-turno o documentos largos.
- Degradación de calidad a 3.0 bpw: GSM8K-TR baja de 61,41 a 57,16 y HellaSwag-TR de 68,15 a 66,92 respecto al original.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo o robustez.
- Compatibilidad restringida: el formato EXL3 solo funciona con exllamav3, lo que limita las opciones de despliegue y ecosistema.
- Sin datos de entrenamiento publicados: no se puede evaluar la composición del dataset ni posibles sesgos de origen.
- El repositorio tiene muy pocas descargas (3) y ningún "like", lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UlkuTuncerKucuktas/Bilge-9B-base-exl3
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Portal TRUBA: https://portal.truba.gov.tr
- Convocatoria MareNostrum 5: https://indico.truba.gov.tr/e/marenostrum5
- BSC AI Factory: https://bsc-aifactory.eu

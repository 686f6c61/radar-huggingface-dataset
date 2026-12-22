# ThowiLabs/Muse-Glimmer-1.5-30B-OrcaRouter-Abliterated-repack

## Resumen

Muse-Glimmer-1.5-30B-OrcaRouter-Abliterated-repack es un empaquetado listo para ejecutar de un modelo multimodal de 30B (27.854.794.240 parámetros según los metadatos del Hub) derivado de meta-models/Muse-Glimmer-1.5-30B. El autor, ThowiLabs, no entrena el modelo: combina la versión abliterated de orcarouter con el proyector de visión de unsloth, añade un drafter especulativo DFlash-2 y distribuye un runtime llama.cpp b13550 CUDA 12.8 precompilado junto con scripts de arranque adaptativo por VRAM.

El interés práctico es que elimina la fricción de despliegue: un único repositorio contiene pesos GGUF en dos tiers (18G e 12G), proyector multimodal, drafter, binarios y un `serve.sh` que detecta la VRAM disponible y selecciona configuración de contexto y cuantización. La API es compatible con OpenAI en `/v1` y expone interfaz web en `/`.

La relevancia actual reside en la combinación de tres factores poco habituales en un mismo paquete: cuantizaciones agresivas (IQ4_XS/IQ2_M con imatrix) para caber en GPUs de consumo, decodificación especulativa mediante DFlash-2 y soporte de entrada texto/imagen/vídeo. La licencia declarada es Apache 2.0, aunque conviene revisar las condiciones del modelo base y de las variantes abliterated antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (tier >=20 GiB), 65.536 (tier 11-16 GiB), 8.192 (CPU) |
| Tipos de cuantizacion | IQ4_XS (Mix 18G), IQ2_M (Mix 12G); drafter y proyector en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 33,7 GB |
| Pipeline | image-text-to-text |
| Runtime incluido | llama.cpp b13550, CUDA 12.8, x64 Ubuntu |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (número de capas, tipo de atención, mecanismos de visión) ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí documenta la model card es la composición del repack: parte de la variante abliterated de orcarouter, incorpora el proyector de visión de unsloth y añade un drafter especulativo DFlash-2 (explícitamente indicado como "no es MTP").

La innovación técnica destacable de este empaquetado es la decodificación especulativa con DFlash-2, que acelera la generación al proponer tokens candidatos verificados por el modelo principal. Además, el uso de cuantización IQ con imatrix y la separación en dos tiers de tamaño permiten ajustar el equilibrio calidad/VRAM. El arranque adaptativo de `serve.sh` selecciona automáticamente tier, contexto y si se carga visión o no según la VRAM detectada.

## Capacidades

- Generación de texto conversacional multi-turno con API compatible OpenAI.
- Entrada multimodal texto/imagen/vídeo mediante el proyector `mmproj` (solo en el tier de >=20 GiB VRAM).
- Modo de razonamiento configurable: `xhigh` por defecto y `reasoning_effort: low` para respuestas rápidas.
- Decodificación especulativa con drafter DFlash-2 para reducir latencia.
- Contexto largo de hasta 262.144 tokens en el tier grande.
- Servidor HTTP con interfaz web integrada y endpoint `/v1`.
- Tunel temporal (`tunnel.py`) para exponer el servidor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local con contexto largo: el tier de 18G admite 262.144 tokens, suficiente para mantener conversaciones extensas o analizar documentos largos sin truncar, con API OpenAI para integrarlo en aplicaciones existentes.
- Análisis de imágenes y vídeo en local: el proyector `mmproj` habilita entrada texto/imagen/vídeo en el tier grande, útil para describir capturas, extraer información de documentos escaneados o resumir clips sin enviar datos a la nube.
- Despliegue en estaciones de trabajo con GPU de consumo: el tier de 12G (IQ2_M) está pensado para GPUs de 11-16 GiB o CPU, permitiendo ejecutar un modelo de ~28B en hardware modesto con contexto de 65.536 tokens.
- Servidor de inferencia autoalojado con arranque automático: `serve.sh` detecta la VRAM y elige tier y contexto, lo que simplifica poner en marcha un endpoint compatible OpenAI en entornos donde el hardware varía entre máquinas.
- Generación de respuestas rápidas en producción: con `reasoning_effort: low` y decodificación especulativa DFlash-2 se reduce la latencia para casos donde no se requiere razonamiento profundo, como clasificación o respuestas cortas.
- Investigación sobre modelos abliterated: el repack facilita evaluar el comportamiento de una variante sin rechazos en tareas de red teaming o análisis de sesgos, con el runtime y los scripts ya resueltos.
- Prototipado en cuaderno: el `.ipynb` incluido permite lanzar el modelo en entornos tipo Jupyter sin configurar manualmente llama.cpp ni los parámetros de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: >=20 GiB para el tier principal (IQ4_XS + visión + DFlash-2, contexto 262.144); 11-16 GiB para el tier pequeño (IQ2_M + DFlash-2 sin visión, contexto 65.536); CPU para IQ2_M con contexto 8.192.
- GPU recomendadas: no se especifican modelos concretos; el runtime incluido es llama.cpp b13550 con CUDA 12.8 para x64 Ubuntu.
- Cabe en GPU de consumo: sí, en el rango de 11-16 GiB con el tier IQ2_M (sin visión).
- Opciones de despliegue: llama.cpp (runtime precompilado incluido), servidor HTTP con API compatible OpenAI en `http://localhost:8080/v1`, interfaz web en `/`, y `tunnel.py` para exponer el servidor.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash-2 está orientada a reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThowiLabs/Muse-Glimmer-1.5-30B-OrcaRouter-Abliterated-repack | ~27,85B | hasta 262.144 | sí (texto/imagen/vídeo) | apache-2.0 | GGUF en HF |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~27,85B | no disponible | sí | no disponible | HF |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~27,85B | no disponible | sí (proyector incluido) | no disponible | GGUF en HF |
| orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF | ~27,85B | no disponible | no disponible | no disponible | GGUF en HF |

Los tres modelos comparables son las fuentes del repack, por lo que comparten arquitectura y tamaño; las diferencias están en el empaquetado (runtime, scripts, drafter DFlash-2 y tiers de cuantización) y en el carácter abliterated de la variante de orcarouter. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo ha sido modificado para reducir rechazos; puede producir contenido que el modelo base evitaría, con implicaciones legales y de seguridad en producción.
- No hay información sobre idiomas soportados; el rendimiento en castellano no está verificado.
- No se han publicado benchmarks, por lo que la calidad real frente al modelo base o a otras variantes no está cuantificada.
- La cuantización IQ2_M del tier pequeño implica pérdida de calidad apreciable frente a IQ4_XS; el tier de 11-16 GiB además prescinde de visión.
- El contexto máximo de 262.144 tokens solo aplica al tier de >=20 GiB; en el resto se reduce a 65.536 o 8.192.
- La licencia apache-2.0 se declara en el repack, pero conviene verificar las condiciones del modelo base y de las variantes abliterated antes de uso comercial.
- El runtime está precompilado para Ubuntu x64 con CUDA 12.8; otros sistemas requieren compilar llama.cpp por separado.
- El drafter DFlash-2 no es MTP; su compatibilidad con futuras versiones de llama.cpp no está garantizada.
- Riesgo de alucinación: no disponible en la información proporcionada, pero aplicable a cualquier modelo generativo sin benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThowiLabs/Muse-Glimmer-1.5-30B-OrcaRouter-Abliterated-repack
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de unsloth (proyector de visión): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Variante abliterated de orcarouter: https://huggingface.co/orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF

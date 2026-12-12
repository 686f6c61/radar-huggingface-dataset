# od2961/wikispeedia-checkpoints-2026-10

## Resumen

El repositorio `od2961/wikispeedia-checkpoints-2026-10` es un archivo de investigación publicado en Hugging Face que preserva checkpoints verificados de modelos Qwen2.5 (3B y 7B Instruct) sometidos a experimentos de ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) sobre la tarea Wikispeedia, un entorno de navegación por grafos de artículos de Wikipedia. No se trata de un modelo único entrenado de cero, sino de una colección de exportaciones inmutables de experimentos en curso, con catálogos (`catalog.json` y `legacy-catalog.json`) que marcan la disponibilidad verificada de cada checkpoint.

El interés técnico reside en su protocolo de preservación: cada checkpoint conserva sus ficheros Transformers o PEFT originales, y los archivos compactos usan un formato propio (`hf-byte-xor-zstd-v1`) basado en XOR de bytes y compresión Zstandard contra shards de referencia, con verificación SHA-256 de cada fichero original. Esto permite almacenar derivados de Qwen2.5 sin cuantización ni conversión de pesos, manteniendo la trazabilidad completa para reproducibilidad científica.

La pregunta de investigación central es si el RL incrementa el uso de edición o atajos frente a una navegación sin edición, y cómo el entrenamiento neutro versus el de "no editar" modifica ese comportamiento. El autor advierte explícitamente que la disponibilidad de un modelo no constituye evidencia de mejora de rendimiento. El repositorio fue transferido a la organización `hamlab-princeton` el 20 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivados de Qwen2.5-3B-Instruct y Qwen2.5-7B-Instruct) |
| Parametros totales | 3B y 7B según checkpoint (modelos base Qwen2.5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5; no confirmada) |
| Tipos de cuantizacion | ninguno aplicado durante el archivado; los pesos se preservan en su precision original (se menciona RL en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para todos los checkpoints derivados de 7B; Qwen Research License solo para los checkpoints históricos `qwen25-3b`; licencia agregada `checkpoint-specific-qwen-licenses` |
| Formato de pesos | safetensors / ficheros Transformers y PEFT originales; formato compacto `hf-byte-xor-zstd-v1` (XOR de bytes + Zstandard) |

## Arquitectura y entrenamiento

Los checkpoints derivan de la familia Qwen2.5-Instruct (3B y 7B), arquitectura transformer decoder-only con atención completa. Sobre esa base se aplicaron dos fases: SFT (supervisión sobre datos originales de Wikispeedia, con variantes CoT on/off y filtrado por éxito de meta/camino más corto) y RL con recompensas de llegada y de camino más corto (protocolo corregido en `no-interface-rl-fp32-20261010`). Existen familias experimentales separadas: entrenamiento "do-not-edit" con herramientas de edición disponibles, brazos de navegación sin demostraciones de edición, y un warm start de navegación enseñado explícitamente.

Una innovación destacable es el propio mecanismo de archivado: los checkpoints compactos se reconstruyen con `restore.py`, que aplica XOR de bytes y descompresión Zstandard contra shards completos retenidos y verifica el SHA-256 de cada fichero original, sin cuantización ni fusión de brazos experimentales. Los adaptadores PEFT históricos conservan su configuración original, incluida una ruta local de modelo base, por lo que deben cargarse indicando explícitamente `Qwen/Qwen2.5-7B-Instruct` como base. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento sobre la base Qwen2.5-Instruct (capacidades heredadas del modelo base, no re-evaluadas en la información disponible).
- Navegación interactiva en el entorno Wikispeedia: selección de enlaces para transitar entre artículos de Wikipedia hacia un objetivo.
- Uso de herramientas de edición del entorno en los brazos "do-not-edit" (herramientas disponibles durante el entrenamiento).
- Razonamiento multi-paso con cadena de pensamiento (CoT on/off en los brazos de SFT).
- Comportamiento modulado por RL: las políticas entrenadas con recompensas de llegada y camino más corto.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo sobre agentes de navegación: usar los checkpoints RL para estudiar cómo las recompensas de llegada y camino más corto moldean la política de selección de enlaces en Wikispeedia, comparando brazos con y sin edición.
- Reproducibilidad de experimentos de SFT: cargar los checkpoints SFT inicializadores para replicar las condiciones de partida de los brazos RL y validar los resultados publicados en el informe de experimentos.
- Estudio de atajos y edición en agentes: analizar si el entrenamiento "do-not-edit" reduce el uso de atajos frente al entrenamiento neutro, usando los checkpoints emparejados de ambas familias.
- Auditoría de preservación de pesos: emplear `restore.py` y los metadatos SHA-256 para verificar la integridad de derivados de Qwen2.5 en pipelines de investigación que exigen trazabilidad byte a byte.
- Análisis de cadenas de razonamiento: explotar los datos de razonamiento guardados en el dataset compañero (`wikispeedia-evidence-2026-10`) para estudiar cómo el CoT on/off afecta al éxito de navegación.
- Diagnóstico histórico: cargar los checkpoints legacy (smoke runs 3B/7B) para comparar protocolos antiguos frente al estudio actual de 7B, sin agruparlos estadísticamente.
- Base para nuevos experimentos de RL: partir de los inicializadores SFT verificados como punto de arranque de protocolos propios, respetando la licencia Apache-2.0 de los derivados de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un informe de experimentos fechado (con posible acceso restringido al propietario) y advierte que la disponibilidad de un checkpoint no es evidencia de mejora de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia de los modelos base, un 3B en fp16 requiere aproximadamente 6-7 GB y un 7B en fp16 aproximadamente 14-16 GB (estimación estándar, no confirmada en la información proporcionada).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, un 7B en fp16 cabe en A100, H100 y RTX 4090 (24 GB).
- Cabe en GPU de consumo: previsiblemente el 3B en fp16 y el 7B en cuantización de 8 bits o inferior en GPUs de 24 GB; no confirmado por el autor.
- Despliegue: carga directa con Transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder` y `revision`); los adaptadores PEFT requieren cargar la base Qwen2.5-7B-Instruct y luego el adaptador restaurado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repo ocupa 3944.9 GB; los checkpoints compactos deben restaurarse localmente antes de cargarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wikispeedia-checkpoints-2026-10 (este) | 3B / 7B | no disponible | Checkpoints SFT/RL de investigación sobre navegación Wikispeedia | Apache-2.0 (7B) / Qwen Research (3B histórico) | Pública en HF, con catálogo de disponibilidad |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K (según model card oficial de Qwen, no verificada aquí) | Modelo instructivo generalista | Apache-2.0 | Pública en HF |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32K (según model card oficial de Qwen, no verificada aquí) | Modelo instructivo generalista | Qwen Research License | Pública en HF |

La comparación con otros archivos de checkpoints de RL para agentes de navegación no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general listo para producción: son exportaciones de investigación con protocolos heterogéneos que no deben agruparse estadísticamente entre sí.
- La disponibilidad de un checkpoint no implica que haya mejorado el rendimiento; el autor lo advierte explícitamente.
- El repositorio pesa 3944.9 GB y muchos checkpoints requieren restauración previa con `restore.py` antes de poder cargarse.
- Los adaptadores PEFT históricos apuntan a rutas locales de modelo base y deben cargarse indicando explícitamente `Qwen/Qwen2.5-7B-Instruct`.
- Licencia mixta: solo los checkpoints derivados de 7B son Apache-2.0; los `qwen25-3b` históricos usan la Qwen Research License, con posibles restricciones de uso comercial.
- No se especifican idiomas soportados ni evaluación multilingüe; el uso previsto es la tarea Wikispeedia en inglés (Wikipedia).
- Riesgo de alucinación y sesgos: heredados de Qwen2.5-Instruct, no evaluados en la información disponible.
- El informe de experimentos puede requerir acceso del propietario, lo que limita la verificación independiente de resultados.
- No contiene datasets de entrenamiento, conversaciones en bruto, credenciales ni estado de optimizador/RNG para reanudar entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/od2961/wikispeedia-checkpoints-2026-10
- Dataset compañero de evidencias: https://huggingface.co/datasets/od2961/wikispeedia-evidence-2026-10
- Informe de experimentos fechado: https://wikispeedia-evidence-oct6.ldaliberti.chatgpt.site/
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research License (3B): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE

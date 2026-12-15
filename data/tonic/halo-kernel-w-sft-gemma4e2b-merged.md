# Tonic/halo-kernel-w-sft-gemma4e2b-merged

## Resumen

halo-kernel-w-sft-gemma4e2b-merged es un modelo de generacion de texto de 4.022.468.096 parametros obtenido al fusionar (merge) el adaptador LoRA `Tonic/halo-kernel-w-sft-gemma4e2b` sobre los pesos completos del modelo base Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario Tonic en Hugging Face dentro de la White Circle Halo Competition (track `ft-hf`, con fecha de corte el 10 de diciembre de 2026 y lider de equipo @Josephrp). El adaptador se entreno con la herramienta Halo sobre trayectorias verificadas de escritura de kernels (`Tonic/halo-kernel-traj-v2`).

El modelo esta especializado en la generacion de codigo de kernels (kernel-writing), un nicho tecnico donde el ajuste fino sobre trayectorias verificadas busca mejorar la precision sintactica y semantica frente al modelo base generalista. Al derivar de Qwen3-4B-Instruct-2507, hereda la arquitectura transformer densa del modelo original, su ventana de contexto y su licencia Apache 2.0, lo que facilita su reutilizacion comercial.

Su relevancia es acotada: se trata de un artefacto de competicion con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada ni resultados de evaluacion publicados en la informacion disponible. Es util como referencia para quienes participan en competiciones de ajuste fino de modelos o investigan el entrenamiento con trayectorias verificadas, pero no debe tratarse como un modelo listo para produccion sin evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen3-4B-Instruct-2507; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el repo contiene pesos en safetensors (tamano del repo: 8,1 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar un adaptador LoRA (`Tonic/halo-kernel-w-sft-gemma4e2b`) sobre los pesos de Qwen/Qwen3-4B-Instruct-2507 mediante el script `competition/daytona_materialize.py merge` ejecutado en Daytona. El adaptador se entreno con Halo sobre trayectorias verificadas de escritura de kernels procedentes del dataset `Tonic/halo-kernel-traj-v2`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La arquitectura subyacente corresponde a la del modelo base Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. No se dispone de detalles adicionales sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Escritura de codigo de kernels, especialidad principal del ajuste fino con trayectorias verificadas.
- Razonamiento y matematicas: capacidades presumibles del modelo base, no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de kernels para competiciones de ajuste fino: el modelo sirve como artefacto de referencia en la White Circle Halo Competition, donde se evalua con `python -m competition.eval_kernel --holdout 4 --seed 64122`; es adecuado porque fue entrenado especificamente sobre trayectorias verificadas de kernel-writing.
- Investigacion sobre fusion de adaptadores LoRA: permite reproducir el pipeline de merge documentado (`competition/daytona_materialize.py merge`) y estudiar el efecto del ajuste fino sobre el modelo base.
- Prototipado de asistentes de codigo para kernels: el modelo puede integrarse en entornos de desarrollo para sugerir implementaciones de kernels, aunque requiere validacion humana por la ausencia de benchmarks publicados.
- Evaluacion comparativa de tecnicas de SFT: al derivar de un modelo base conocido (Qwen3-4B-Instruct-2507), permite medir la ganancia del ajuste fino con trayectorias verificadas frente al modelo original.
- Base para ajuste fino adicional: al estar bajo licencia Apache 2.0 y en formato safetensors con transformers, puede reentrenarse o adaptarse a dominios relacionados.
- Despliegue experimental en endpoints compatibles: el modelo incluye la etiqueta `endpoints_compatible` y `text-generation-inference`, lo que facilita su servicio mediante TGI en entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia orientativa, un modelo denso de 4.000 millones de parametros en bf16 ocupa aproximadamente 8 GB de pesos, y en cuantizacion de 4 bits alrededor de 2-3 GB, pero estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano, es plausible en GPUs con 8-12 GB de VRAM en cuantizacion, pero no hay datos del autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-kernel-w-sft-gemma4e2b-merged | 4.022.468.096 | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste fino de Qwen3-4B-Instruct-2507 para kernel-writing |
| Qwen/Qwen3-4B-Instruct-2507 | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face (modelo base) | Modelo base sin ajuste especifico de kernels |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Qwen3-4B-Instruct-2507, puede arrastrar los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas que cuantifiquen la fiabilidad del modelo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir un contexto largo sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir sus respectivas condiciones; no se detallan restricciones adicionales en la informacion disponible.
- Caveats para produccion: se trata de un artefacto de competicion con 0 descargas y 0 likes, sin model card detallada ni evaluacion independiente; no se recomienda su uso en produccion sin una evaluacion propia y sin verificar el comportamiento en el dominio objetivo.
- El nombre del repositorio menciona "gemma4e2b", lo que puede inducir a confusion sobre el modelo base; los metadatos confirman que el base_model es Qwen/Qwen3-4B-Instruct-2507.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gemma4e2b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA (mencionado en la model card): `Tonic/halo-kernel-w-sft-gemma4e2b` (URL no proporcionada en la informacion disponible)
- Dataset de trayectorias (mencionado en la model card): `Tonic/halo-kernel-traj-v2` (URL no proporcionada en la informacion disponible)
- Resultados de busqueda web: no se encontraron enlaces relevantes al modelo; los resultados devueltos corresponden a entidades no relacionadas (Tonic App, agua tonica, Tonic water, Boutique Tonic).

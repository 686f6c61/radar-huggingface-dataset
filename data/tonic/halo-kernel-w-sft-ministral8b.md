# Tonic/halo-kernel-w-sft-ministral8b

## Resumen

`Tonic/halo-kernel-w-sft-ministral8b` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, publicado por el usuario Tonic. Su propósito es especializar al modelo base en la escritura de kernels (kernel-writer), es decir, en la generación de código de bajo nivel para operaciones de cómputo, dentro del contexto de la competición White Circle Halo Competition (track `ft-hf`, con fecha límite el 10 de diciembre de 2026).

El adaptador se entrenó con el framework Halo (`scripts/training/sft.py`) usando r=64, una tasa de aprendizaje de 1e-4, 1.0 época y el modelo base en bf16, sobre 1955 filas verificadas del conjunto `Tonic/halo-kernel-traj-v2/sft.jsonl`. El entrenamiento se realizó en una RTX 4090 en Daytona, con el equipo liderado por @Josephrp.

Es relevante porque muestra un caso concreto de especialización mediante LoRA sobre un modelo de 8B de Mistral, con un objetivo muy técnico (generación de kernels) y un pipeline reproducible. Al ser un adaptador PEFT, no es un modelo autónomo: requiere cargar el modelo base y aplicar los pesos LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ministral 3 8B Instruct); adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA de r=64 sobre un modelo base de 8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) de rango r=64 aplicado sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer de 8B parámetros de la familia Ministral de Mistral AI. El ajuste se realizó con el framework Halo mediante el script `scripts/training/sft.py`, con tasa de aprendizaje 1e-4, 1.0 época y el modelo base en bf16.

Los datos de entrenamiento son 1955 filas verificadas del conjunto `Tonic/halo-kernel-traj-v2/sft.jsonl`, orientadas a la tarea de kernel-writer. No se dispone de información sobre la composición detallada del dataset, el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El entrenamiento se ejecutó en una única RTX 4090 en Daytona.

## Capacidades

- Generación de código especializada en escritura de kernels (kernel-writer), según el objetivo declarado del adaptador.
- Hereda las capacidades del modelo base Ministral 3 8B Instruct (generación de texto, razonamiento, código), aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de kernels de cómputo: el adaptador está entrenado específicamente para escribir kernels, por lo que puede usarse para producir implementaciones de operaciones de bajo nivel a partir de descripciones o firmas de funciones.
- Asistencia en optimización de código de bajo nivel: integrado en un flujo de desarrollo, puede proponer variantes de kernels para revisión humana antes de compilarlas y medirlas.
- Prototipado rápido en investigación de sistemas: útil para generar borradores de kernels que luego se validan y ajustan manualmente.
- Evaluación comparativa de técnicas de SFT con LoRA: al ser un adaptador reproducible con hiperparámetros documentados (r=64, lr 1e-4, 1 época), sirve como referencia para experimentos de ajuste sobre modelos de 8B.
- Reproducción de experimentos de competición: el pipeline Halo y el dataset permiten reproducir o extender el entrenamiento en hardware consumer (RTX 4090).
- Integración como adaptador en pipelines PEFT: puede cargarse sobre el modelo base en entornos que ya usan `peft` para aplicar especializaciones sin duplicar los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.7 GB en disco; requiere cargar además el modelo base Ministral 3 8B en BF16 (aproximadamente 16 GB de pesos), por lo que la VRAM necesaria para inferencia depende del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se realizó en una RTX 4090.
- Cabe en GPU consumer: sí, el entrenamiento se ejecutó en una RTX 4090; la inferencia con el modelo base en BF16 requiere más VRAM que el adaptador solo.
- Opciones de despliegue: no disponible en la información proporcionada; al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: sin el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` no puede utilizarse.
- El entrenamiento se realizó sobre 1955 filas y 1.0 época, lo que puede limitar la generalización fuera de la distribución del dataset de kernels.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de calidad en producción.
- No se dispone de información sobre idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0 declarada en el adaptador; deben verificarse las condiciones del modelo base y del dataset utilizado.
- Publicado en el contexto de una competición (White Circle Halo Competition), por lo que su mantenimiento y soporte posterior no están garantizados.
- Descargas registradas: 0; likes: 1, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-ministral8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: `Tonic/halo-kernel-traj-v2` (referenciado en la model card; no se proporciona URL directa)
- Resultados de búsqueda web: no relevantes (las búsquedas devolvieron resultados sobre Tonic App, agua tónica, ToNIC y Etonic, sin relación con el modelo).

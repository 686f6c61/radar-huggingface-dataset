# OpenLatentLab/LATENT-Tally

## Resumen

LATΞNT Tally es un modelo de lenguaje en formato GGUF, cuantizado a Q4_K_M (2,49 GB), desarrollado por OpenLatentLab y derivado del modelo destilado mradermacher/Grok-3-reasoning-gemma3-4B-distilled-HF-GGUF, que a su vez se basa en Gemma 3 4B. Su propósito declarado es acompañar a una hoja de cálculo local (desk.py) para revisar operaciones simuladas (paper trades) y comparar rangos de liquidez en Meteora DLMM sobre Solana: el script calcula costes, comisiones, slippage y break-even con aritmética decimal, y el modelo formula preguntas críticas sobre los supuestos del cálculo.

Con 3.880.263.168 parámetros de pesos completos y un tamaño de repositorio de 2,5 GB, está pensado para inferencia local en equipos de consumo mediante llama.cpp, con plantilla de chat y ajustes de muestreo incluidos para revisiones de paper trades. Es relevante ahora porque ejemplifica un patrón de "modelo pequeño especializado + herramienta determinista": la aritmética la hace el código y el LLM aporta la capa de razonamiento sobre supuestos, lo que reduce el riesgo de alucinación numérica en un dominio sensible como el financiero.

La ficha se basa únicamente en la información disponible en el Hub y la model card; no hay datos de benchmarks, idiomas adicionales ni resultados de evaluación publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3 4B vía destilado de Grok-3 reasoning); detalles finos no disponibles |
| Parametros totales | 3.880.263.168 (~3,88 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido); no se listan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma (términos del modelo Gemma), con archivos adicionales de aviso, atribución y política de uso |
| Formato de pesos | GGUF (llama.cpp) |
| Pipeline | text-generation |
| Modelo base | mradermacher/Grok-3-reasoning-gemma3-4B-distilled-HF-GGUF |
| Tamaño del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El modelo es una derivación en GGUF cuantizado a Q4_K_M del checkpoint mradermacher/Grok-3-reasoning-gemma3-4B-distilled-HF-GGUF, que a su vez destila capacidades de razonamiento de Grok-3 sobre una base Gemma 3 4B. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles. Tampoco se detalla si se aplicó un ajuste específico para el dominio de trading/DeFi más allá de la plantilla de chat y los valores por defecto de muestreo incluidos en el repositorio.

La innovación destacable no está en la arquitectura del LLM, sino en el diseño del sistema que lo acompaña: un script Python (desk.py, solo biblioteca estándar) ejecuta todos los cálculos con aritmética decimal (coste de compra, ingresos de venta, resultado neto y break-even con hasta 12 dígitos significativos), de modo que el modelo no realiza operaciones numéricas sino que selecciona preguntas de revisión sobre los supuestos. El repositorio incluye además un "Stack" (LATENT-Tally.json) que configura el rol Think con Fee Lens, Trade Debrief y Paper receipt, sin historial de chat ni datos de cuenta. Se menciona el uso de etiquetas think en el modo de razonamiento.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat incluida.
- Razonamiento orientado a revisión de supuestos en operaciones simuladas (paper trades): comisiones por lado, slippage en puntos básicos, costes fijos y break-even.
- Explicación de recibos de operaciones: interpreta entradas como resultado bruto, comisiones de compra/venta, slippage y resultado neto, y señala qué ocultó un precio plano.
- Comparación de rangos de liquidez en Meteora DLMM: interpreta bins activos, espaciado y movimiento de bins para determinar cuándo una posición pasa a ser de un solo lado.
- Selección de preguntas de revisión a partir de una lista generada por el script local (no ejecuta operaciones ni proyecta retornos).
- Ejecución local en dispositivo (on-device) con llama.cpp.
- No se documentan capacidades de visión, audio, tool calling, uso de agentes ni multilingüismo más allá del inglés.

## Casos de uso

- Revisión de paper trades: el script desk.py calcula coste de compra, ingresos de venta, resultado neto y break-even a partir de un JSON; el modelo formula preguntas sobre los supuestos (por ejemplo, comisiones asumidas en el activo cotizado frente a otros activos). Adecuado porque separa aritmética determinista de razonamiento cualitativo.
- Auditoría rápida de recibos de operaciones: dada una entrada como "resultado bruto $0, comisión de compra $21, comisión de venta $21, slippage $0, neto −$42", el modelo explica que una ida y vuelta de 100 unidades a $10 con 2,1 % por lado cuesta $21 en la entrada y $21 en la salida. Útil para formación y detección de costes ocultos.
- Comparación de rangos DLMM en Meteora: con datos finalizados de un pool SOL/USDC (bin activo y espaciado), se comparan posiciones estrechas (21 bins) y amplias (61 bins) y se determina cuándo una sale de rango. El modelo ayuda a razonar sobre cobertura y liquidez, con la tabla calculada por el script.
- Educación y onboarding en DeFi: el flujo "hoja de cálculo + preguntas del modelo" sirve para explicar a usuarios noveles por qué un precio plano puede generar pérdidas netas por comisiones y slippage.
- Inferencia local sin red: al ser un GGUF Q4_K_M de 2,49 GB ejecutable con llama.cpp, encaja en entornos de escritorio o portátiles sin GPU dedicada y sin enviar datos a la nube.
- Integración en prototipos de herramientas de escritorio: el script no hace peticiones de red ni ejecuta operaciones, por lo que puede embeberse en utilidades internas de análisis de costes con revisión asistida por LLM.
- Flujos con "Stacks" en la aplicación LATΞNT: importación del archivo LATENT-Tally.json para aplicar ajustes de muestreo y rol Think en revisiones de operaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF incluido (Q4_K_M) ocupa 2,49 GB; con overhead de contexto y runtime se sitúa aproximadamente en 3-4 GB, aunque no se publican cifras oficiales.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más de VRAM debería ser suficiente para el archivo Q4_K_M.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores con 8 GB o más; también en GPUs integradas o CPU mediante llama.cpp, aunque el rendimiento no está documentado.
- Opciones de despliegue: llama.cpp (formato GGUF y etiqueta llama-cpp), la CLI de Hugging Face para descarga, y la aplicación LATΞNT para importar el Stack. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenLatentLab/LATENT-Tally | ~3,88B | No disponible | Gemma | GGUF Q4_K_M | Derivado de Grok-3 reasoning Gemma 3 4B distilled; flujo local con desk.py |
| mradermacher/Grok-3-reasoning-gemma3-4B-distilled-HF-GGUF | ~4B (base) | No disponible | Gemma | GGUF | Modelo base directo del que deriva Tally |
| Gemma 3 4B (original) | ~4B | No disponible en esta ficha | Gemma | Safetensors/GGUF | Modelo base de la familia |

No se dispone de datos de rendimiento comparado ni de otras alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`, sin soporte multilingüe documentado.
- Riesgo de alucinación en cifras: el diseño mitiga esto delegando los cálculos en desk.py, pero el modelo puede generar explicaciones incorrectas si se le pide calcular por sí mismo; no debe usarse como fuente de verdad numérica.
- Ámbito restringido: las operaciones son simuladas (fictional, long-only paper fills), con comisiones asumidas en el activo cotizado; venues reales pueden cobrar en otros activos o con tasas variables.
- No ejecuta operaciones ni hace peticiones de red; no proyecta retornos ni mueve fondos.
- Licencia Gemma: existen términos específicos (LICENSE, USE_POLICY, Notice) que deben revisarse antes de uso comercial; no es una licencia permisiva genérica.
- Longitud de contexto no documentada: limita el diseño de conversaciones multi-turno largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario mínimos.
- Los datos del pool Meteora citados en la card corresponden a una lectura puntual ("finalized read") y las posiciones son hipotéticas; los rangos pueden incluir el bin activo sin generar rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLatentLab/LATENT-Tally
- Archivos del repositorio: https://huggingface.co/OpenLatentLab/LATENT-Tally/tree/main
- Perfil del autor: https://huggingface.co/OpenLatentLab
- Web de LATΞNT: https://openlatent.net/
- Aplicación LATΞNT (modelos): https://openlatent.net/app/#models
- Aplicación LATΞNT (stacks): https://openlatent.net/app/#stacks
- Documentación: https://openlatent.net/docs
- Descarga del Stack: https://huggingface.co/OpenLatentLab/LATENT-Tally/resolve/main/LATENT-Tally.json?download=true
- Licencia: https://huggingface.co/OpenLatentLab/LATENT-Tally/blob/main/LICENSE
- X: https://x.com/openlatent
- GitHub: https://github.com/OpenLatentLab/latent
- Pool SOL/USDC en Meteora: https://www.meteora.ag/dlmm/5rCf1DM8LjKTw4YqhnoLcngyZYeNnQqztScTogYHAS6
- Modelo base: https://huggingface.co/mradermacher/Grok-3-reasoning-gemma3-4B-distilled-HF-GGUF
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli

# subbuzdesk/gemma4-financial-sentiment

## Resumen

`subbuzdesk/gemma4-financial-sentiment` es un ajuste fino experimental de Google Gemma 4 E2B-it, publicado por AMBIAKSHI TECHNOLOGY LLC, orientado a clasificar el sentimiento de frases de noticias financieras en ingles en tres categorias: `BULLISH` (positivo), `BEARISH` (negativo) y `NEUTRAL`. El modelo recibe una frase y devuelve una salida estructurada con el sentimiento, un campo `stock_signal` (alias del propio sentimiento) y un campo `confidence`.

El ajuste se realizo mediante LoRA de rango 16 sobre el modelo base, fusionado posteriormente y cuantizado a 4 bits en formato GGUF (Q4_K_M), con un total de 4.647.450.147 parametros segun los metadatos del Hub y un peso de 3,43 GB. El entrenamiento emplea el dataset Financial PhraseBank, compuesto por unas 4.800 frases etiquetadas manualmente por expertos en mercados financieros.

Su relevancia es limitada y de caracter investigador: el propio autor elimino las metricas publicadas previamente por no poder justificar su metodologia, advierte que el campo `confidence` no es fiable y restringe el uso a investigacion y aprendizaje debido a la licencia CC BY-NC-SA 3.0 del dataset de entrenamiento. No obstante, sirve como ejemplo reproducible de ajuste ligero y despliegue local con Ollama para tareas de analisis de sentimiento financiero en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 E2B-it) con adaptador LoRA rango 16 fusionado |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 3,43 GB); el adaptador LoRA se fusiona antes de cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | `other` / "see-the-license-section"; el modelo base es Apache 2.0, pero los datos de entrenamiento son CC BY-NC-SA 3.0, lo que restringe el uso a investigacion y aprendizaje |
| Formato de pesos | GGUF (`ambiakshi-gemma4-e2b-q4_k_m.gguf`) y `Modelfile` para Ollama; libreria declarada: peft |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer decoder-only de la familia Gemma 4. Sobre el se aplico un ajuste fino con LoRA de rango 16, que despues se fusiono en los pesos base y se redujo a 4 bits mediante cuantizacion Q4_K_M, generando un unico archivo GGUF de 3,43 GB acompanado de un `Modelfile` para Ollama.

Los datos de entrenamiento proceden de Financial PhraseBank (Malo et al., 2014), un corpus de aproximadamente 4.800 frases extraidas de noticias financieras en ingles y etiquetadas por anotadores con conocimiento de mercados. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio proceso de LoRA y cuantizacion.

## Capacidades

- Clasificacion de sentimiento financiero a nivel de frase individual en ingles, con salida en tres etiquetas: `BULLISH`, `BEARISH` y `NEUTRAL`.
- Generacion de texto general heredada del modelo base Gemma 4 E2B-it (capacidad no verificada especificamente para este ajuste).
- Salida estructurada en JSON con los campos de sentimiento (`stock_signal` como alias y `confidence`), aunque el autor advierte que la salida puede no ser JSON valido.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue: unicamente ingles, segun los metadatos.

## Casos de uso

- Clasificacion por lotes de titulares financieros en ingles: util para investigacion academica o prototipos que necesiten etiquetar rapidamente miles de frases con sentimiento positivo, negativo o neutro.
- Filtrado exploratorio de noticias para investigacion de mercados: el modelo permite pre-seleccionar frases con sesgo negativo o positivo antes de un analisis humano mas profundo.
- Educacion y aprendizaje sobre ajuste fino: ejemplo practico y reproducible de LoRA + cuantizacion GGUF sobre un modelo Gemma, adecuado para cursos o talleres de IA aplicada.
- Prototipado local con Ollama: el `Modelfile` facilita desplegar el modelo en un portatil o estacion de trabajo sin GPU dedicada para pruebas de concepto.
- Evaluacion de tecnicas de extraccion de sentimiento financiero: base para comparar metodologias de etiquetado o prompts en entornos de investigacion.
- Generacion de datasets sinteticos de prueba: util para construir conjuntos de validacion iniciales de clasificacion de sentimiento sobre noticias financieras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que elimino las cifras de precision y velocidad que aparecian en una version anterior de la model card porque no podia demostrar como se habian medido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB con cuantizacion Q4_K_M (el archivo pesa 3,43 GB, mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; funciona bien en tarjetas consumer como RTX 3060, RTX 4060 o RTX 4090. En A100/H100 el modelo desaprovecha gran parte del hardware pero puede servir para servir multiples instancias.
- Cabe en GPU consumer: si, incluso en GPU integradas o CPU con suficiente memoria RAM (via llama.cpp).
- Opciones de despliegue: Ollama (soporte oficial mediante el `Modelfile` incluido), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible (no se han publicado cifras).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (clasificacion de sentimiento financiero ajustada sobre LLMs pequenos).

## Limitaciones y advertencias

- El modelo fue entrenado exclusivamente con frases individuales; no se ha evaluado su comportamiento en documentos largos como informes anuales.
- El campo `confidence` no es fiable: los valores de entrenamiento eran inventados y no reflejan la certeza real del modelo.
- El campo `stock_signal` es simplemente otra etiqueta del sentimiento; no predice el precio de una accion ni debe usarse como consejo de inversion.
- Puede producir errores de clasificacion y salidas que no sean JSON valido.
- No ofrece garantias de rendimiento: el autor recomienda probar el modelo con ejemplos propios antes de confiar en el.
- La licencia de los datos de entrenamiento (CC BY-NC-SA 3.0) prohibe el uso comercial; el modelo debe utilizarse solo en investigacion y aprendizaje.
- Solo soporta ingles; no hay cobertura multilingue documentada.
- No se especifica la longitud de contexto del modelo base.
- El propio autor califica el proyecto como experimental y advierte explicitamente contra su uso para decisiones de inversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subbuzdesk/gemma4-financial-sentiment
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset Financial PhraseBank: https://huggingface.co/datasets/takala/financial_phrasebank
- Sitio del autor (AMBIAKSHI TECHNOLOGY LLC): https://ambiakshi.com
- Ollama: https://ollama.com
- Referencia del dataset: Malo, P., Sinha, A., Korhonen, P., Wallenius, J., and Takala, P. (2014). "Good debt or bad debt: Detecting semantic orientations in economic texts." Journal of the Association for Information Science and Technology.

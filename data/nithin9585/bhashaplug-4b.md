# Nithin9585/BhashaPlug-4B

## Resumen

BhashaPlug-4B es un sistema de traducción automática especializado en localizar texto de sitios web del inglés a ocho lenguas indias (hindi, maratí, bengalí, guyaratí, tamil, telugu, canarés y malabar). Lo desarrolla Nithin9585 y se distribuye como un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, con licencia Apache 2.0. Su tesis central es que la traducción de webs falla no por calidad lingüística sino por romper el denominado "código" embebido en el texto: marcadores `%s`, placeholders `{name}`, etiquetas HTML, URLs, entidades y nombres de marca.

El modelo aborda ese problema con un entrenamiento DPO guiado por un verificador automático que puntúa las propias traducciones del modelo base y convierte las peores en ejemplos rechazados, sin etiquetado humano ni juez LLM. En inferencia se añade un mecanismo best-of-7 con selección guiada por el mismo verificador y consenso MBR, que descarta cualquier candidato que haya alterado el código.

La relevancia actual está en su perfil de seguridad y autoalojamiento: con 4B parámetros reduce la tasa de código roto al 0,2 % frente al 1,9 % del base y el 0,8 % de un modelo 100 veces mayor (Qwen3.5-397B), aunque su calidad de traducción (chrF++ 51,6) queda por debajo de este último (64,2).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parámetros totales | 4B (modelo base) + adaptadores LoRA |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, hi, mr, bn, gu, ta, te, kn, ml |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El sistema combina un adaptador LoRA sobre Qwen3.5-4B con un pipeline de inferencia específico. El adaptador principal (raíz del repositorio) corresponde a la ronda 4 de entrenamiento; el de la ronda 2 se conserva en `round2/`. El entrenamiento se realizó con DPO sobre recompensas verificables en la plataforma Adaption AutoScientist: se tradujeron 16.000 frases reales de webs y un verificador automático puntuó cada intento, usando las peores salidas del modelo base como ejemplos rechazados. No hubo etiquetado humano ni juez LLM.

En inferencia se genera un conjunto de siete candidatos (la salida greedy del base, cuatro muestreos del base y la salida greedy de cada adaptador) y el verificador selecciona uno sin referencia: exige código exacto, conservación de marcas, uso del script objetivo y, en caso de empate, el candidato con mayor consenso MBR respecto al resto. El repositorio incluye el verificador y el selector en `bhasha/`, junto con todas las salidas de benchmark en `results/`.

## Capacidades

- Traducción de texto web del inglés a ocho lenguas indias con preservación de código embebido.
- Conservación exacta de etiquetas HTML, placeholders `{...}`, marcadores `%s` y `%1$s`, URLs y entidades.
- Mantenimiento de nombres de marca y glosario (Paytm, UPI, WooCommerce, WordPress).
- Escritura en el script correcto de cada lengua objetivo.
- Verificación automática de candidatos y selección best-of-7 con consenso MBR.
- Integración mediante un script de una línea en cualquier web (WordPress, Shopify, HTML plano, React) o vía API del servidor de traducción.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Localización de interfaces de comercio electrónico: botones, menús, fichas de producto y etiquetas de formulario se traducen sin romper placeholders como `{name}` o `%s`, lo que evita páginas con datos ausentes.
- Traducción de mensajes de error y ayuda: el verificador rechaza cualquier salida que altere el código y mantiene el texto original en inglés si la traducción no es segura, de modo que nunca llega contenido corrupto al usuario.
- Despliegue autoalojado con requisitos de privacidad: al ejecutarse en una sola GPU en servidor propio, ningún texto del cliente sale de la infraestructura.
- Plug-in de traducción para sitios WordPress o Shopify: el script de una línea envía el texto al servidor de traducción y aplica las salidas verificadas.
- Localización de campañas y textos de marketing cortos: frases como `%s+ Million` se traducen conservando el marcador y el número final se renderiza correctamente.
- Pipeline de CI/CD de contenidos: la API del sistema permite traducir catálogos de cadenas de recursos de forma automatizada y auditar las salidas con el verificador incluido en el repositorio.

## Benchmarks y rendimiento

WebLoc-Bench: 1.600 cadenas reservadas, 200 por lengua, 1.200 con código.

| Sistema | Código roto | chrF++ | Script incorrecto | Marca rota |
|---|---|---|---|---|
| Qwen3.5-4B (base) | 1,9 % | 49,5 | 8,4 % | 2,0 % |
| Qwen3.5-397B (100 veces mayor) | 0,8 % | 64,2 | 4,9 % | 0,9 % |
| Adaptador ronda 2 solo (greedy) | 4,3 % | 39,2 | 2,4 % | 0,3 % |
| Adaptador ronda 4 solo (greedy) | 2,3 % | 51,4 | 2,9 % | 0,8 % |
| Best-of-6 (solo adaptador ronda 2) | 0,2 % | 50,4 | 1,3 % | 0,2 % |
| Sistema BhashaPlug-4B (best-of-7) | 0,2 % | 51,6 | 1,1 % | 0,2 % |

Desglose por lengua del sistema completo:

| Lengua | bn | gu | hi | kn | ml | mr | ta | te |
|---|---|---|---|---|---|---|---|---|
| Código roto | 0,0 % | 0,7 % | 0,0 % | 0,0 % | 0,7 % | 0,0 % | 0,0 % | 0,0 % |
| chrF++ | 56,6 | 52,3 | 56,4 | 53,4 | 48,6 | 48,6 | 51,1 | 45,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 4B en precisión completa requiere del orden de 8-10 GB y en cuantización de 4 bits alrededor de 3-4 GB, aunque el autor no publica cifras.
- GPU recomendadas: el autor indica "una sola GPU" sin especificar modelo; el despliegue documentado usa vLLM con soporte de LoRA.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en cuantización, aunque no se confirma en la documentación.
- Opciones de despliegue: vLLM con `LoRARequest` (procedimiento documentado); llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles; el best-of-7 multiplica por siete la generación respecto a una pasada greedy única.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Código roto | chrF++ | Licencia | Autoalojable |
|---|---|---|---|---|---|---|
| BhashaPlug-4B | 4B + LoRA | no disponible | 0,2 % | 51,6 | Apache 2.0 | Sí |
| Qwen3.5-4B (base) | 4B | no disponible | 1,9 % | 49,5 | no disponible | Sí |
| Qwen3.5-397B | 397B | no disponible | 0,8 % | 64,2 | no disponible | Costoso |
| Google / Chrome page translate | propietario | no aplica | no disponible | no disponible | propietario | No |

## Limitaciones y advertencias

- La calidad de traducción (chrF++ 51,6) está muy por debajo del modelo de 397B (64,2); el argumento de uso es seguridad y autoalojamiento, no calidad puntera.
- El adaptador de ronda 4 en solitario rompe código en el 2,3 % de las cadenas, más que el propio modelo base; la ventaja depende del pipeline best-of-7 con verificador.
- El sistema está diseñado para texto web corto (botones, menús, etiquetas); su comportamiento en documentos largos o prosa no está evaluado.
- Solo cubre inglés como origen y ocho lenguas indias como destino; no se documentan otros pares.
- No se han publicado datos sobre sesgos, tasas de alucinación en traducción libre ni comportamiento fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene un tamaño de 0,2 GB y 49 descargas, lo que sugiere un proyecto reciente con validación externa limitada.
- El coste computacional del best-of-7 es siete veces el de una generación simple, lo que afecta al throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Nithin9585/BhashaPlug-4B
- Demo: https://huggingface.co/spaces/Nithin9585/BhashaPlug
- Código, datos y benchmark completo: https://github.com/0xnithinmys/Bhashaplug-4B
- Kaggle: https://www.kaggle.com/models/nithin958595/bhashaplug-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
